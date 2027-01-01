#!/usr/bin/env python3
"""Compare reference and reconstructed UI screenshots without Pillow.

Supports non-interlaced PNG colour types 0/2/3/4/6 at bit depths permitted by
PNG (1/2/4/8/16 as appropriate). Modes: `layout` compares normalized edge
maps; `pixel` compares grayscale pixel values with a configurable tolerance.
This is a diagnostic, not behavioural parity or product approval.
"""
from __future__ import annotations
import argparse, json, math, struct, sys, zlib
from pathlib import Path
PNG_SIG=b"\x89PNG\r\n\x1a\n"
class PNGError(ValueError): pass

def _paeth(a,b,c):
    p=a+b-c; pa,pb,pc=abs(p-a),abs(p-b),abs(p-c)
    if pa<=pb and pa<=pc:return a
    if pb<=pc:return b
    return c

def _unfilter_scanlines(decoded,width,height,channels,bit_depth):
    row_bytes=(width*channels*bit_depth+7)//8
    bpp=max(1,(channels*bit_depth+7)//8)
    expected=height*(row_bytes+1)
    if len(decoded)!=expected: raise PNGError(f"decoded scanline length mismatch: expected {expected}, got {len(decoded)}")
    rows=[]; previous=bytearray(row_bytes); offset=0
    for _ in range(height):
        filt=decoded[offset]; offset+=1
        scan=bytearray(decoded[offset:offset+row_bytes]); offset+=row_bytes
        for i in range(row_bytes):
            left=scan[i-bpp] if i>=bpp else 0; up=previous[i]
            upper_left=previous[i-bpp] if i>=bpp else 0
            if filt==1: scan[i]=(scan[i]+left)&255
            elif filt==2: scan[i]=(scan[i]+up)&255
            elif filt==3: scan[i]=(scan[i]+((left+up)//2))&255
            elif filt==4: scan[i]=(scan[i]+_paeth(left,up,upper_left))&255
            elif filt!=0: raise PNGError(f"unsupported PNG filter {filt}")
        rows.append(scan); previous=scan
    return rows

def _samples(row,count,bit_depth):
    if bit_depth==8:return list(row[:count])
    if bit_depth==16:return [int.from_bytes(row[i*2:i*2+2],"big") for i in range(count)]
    mask=(1<<bit_depth)-1; per_byte=8//bit_depth; out=[]
    for i in range(count):
        byte=row[i//per_byte]; shift=8-bit_depth-((i%per_byte)*bit_depth)
        out.append((byte>>shift)&mask)
    return out

def _to8(value,bit_depth):
    maximum=(1<<bit_depth)-1
    return int(round(value*255/maximum))

def _read_png_rgba(path:Path):
    raw=path.read_bytes()
    if not raw.startswith(PNG_SIG):raise PNGError(f"not a PNG file: {path}")
    pos=len(PNG_SIG); width=height=bit_depth=color_type=interlace=None
    palette=transparency=None; compressed=bytearray()
    while pos+12<=len(raw):
        length=struct.unpack(">I",raw[pos:pos+4])[0];pos+=4
        kind=raw[pos:pos+4];pos+=4
        if pos+length+4>len(raw):raise PNGError("truncated PNG chunk")
        data=raw[pos:pos+length];pos+=length
        crc=struct.unpack(">I",raw[pos:pos+4])[0];pos+=4
        if zlib.crc32(kind+data)&0xffffffff!=crc:raise PNGError(f"CRC error in {kind.decode('ascii','replace')} chunk")
        if kind==b"IHDR":
            if length!=13:raise PNGError("invalid IHDR")
            width,height,bit_depth,color_type,compression,filter_method,interlace=struct.unpack(">IIBBBBB",data)
            if compression!=0 or filter_method!=0:raise PNGError("unsupported PNG compression/filter method")
        elif kind==b"PLTE":palette=data
        elif kind==b"tRNS":transparency=data
        elif kind==b"IDAT":compressed.extend(data)
        elif kind==b"IEND":break
    if not width or not height:raise PNGError("missing or invalid PNG dimensions")
    if interlace!=0:raise PNGError("interlaced PNG is not supported")
    allowed={0:{1,2,4,8,16},2:{8,16},3:{1,2,4,8},4:{8,16},6:{8,16}}
    if color_type not in allowed or bit_depth not in allowed[color_type]:raise PNGError(f"unsupported PNG colour type/bit depth: {color_type}/{bit_depth}")
    channels={0:1,2:3,3:1,4:2,6:4}[color_type]
    if color_type==3 and (palette is None or len(palette)%3):raise PNGError("indexed PNG has invalid/missing PLTE")
    try:decoded=zlib.decompress(bytes(compressed))
    except zlib.error as exc:raise PNGError(f"invalid PNG image data: {exc}") from exc
    rows=_unfilter_scanlines(decoded,width,height,channels,bit_depth)
    maxv=(1<<bit_depth)-1; rgb=[]
    tr_gray=int.from_bytes(transparency,"big") if color_type==0 and transparency and len(transparency)==2 else None
    tr_rgb=tuple(int.from_bytes(transparency[i:i+2],"big") for i in (0,2,4)) if color_type==2 and transparency and len(transparency)==6 else None
    for row in rows:
        vals=_samples(row,width*channels,bit_depth)
        for x in range(width):
            px=vals[x*channels:(x+1)*channels]
            if color_type==0:
                g=px[0]; r0=g0=b0=g; alpha=0 if tr_gray==g else maxv
            elif color_type==2:
                r0,g0,b0=px; alpha=0 if tr_rgb==(r0,g0,b0) else maxv
            elif color_type==3:
                idx=px[0]; pi=idx*3
                if pi+2>=len(palette):raise PNGError("palette index outside PLTE")
                r0,g0,b0=palette[pi:pi+3]; alpha=transparency[idx] if transparency and idx<len(transparency) else 255
                # Palette samples are 8-bit regardless of indexed bit depth.
                a=transparency[idx] if transparency and idx<len(transparency) else 255
                rgb.extend((int(round(r0*a/255+255*(1-a/255))),int(round(g0*a/255+255*(1-a/255))),int(round(b0*a/255+255*(1-a/255)))))
                continue
            elif color_type==4:
                g,alpha=px; r0=g0=b0=g
            else:
                r0,g0,b0,alpha=px
            if color_type!=3:
                r,g,b=_to8(r0,bit_depth),_to8(g0,bit_depth),_to8(b0,bit_depth)
                a=_to8(alpha,bit_depth)
                # Composite transparency over white, so transparent canvas pixels do not become black.
                rgb.extend((int(round(r*a/255+255*(1-a/255))),int(round(g*a/255+255*(1-a/255))),int(round(b*a/255+255*(1-a/255)))))
    return width,height,rgb

def read_png(path:Path):
    width,height,rgb=_read_png_rgba(path); gray=[]
    for i in range(0,len(rgb),3):gray.append((2126*rgb[i]+7152*rgb[i+1]+722*rgb[i+2])//10000)
    return width,height,gray

def _resize_gray(width,height,gray,target_width):
    if width==target_width:return width,height,list(gray)
    target_height=max(1,int(round(height*target_width/width))); out=[]
    for y in range(target_height):
        sy=min(height-1,int(y*height/target_height))
        for x in range(target_width):
            sx=min(width-1,int(x*width/target_width));out.append(gray[sy*width+sx])
    return target_width,target_height,out

def _shared_center_crop(wa,ha,a,wb,hb,b):
    common=min(ha,hb)
    def crop(w,h,pixels):
        top=max(0,(h-common)//2); return [pixels[y*w+x] for y in range(top,top+common) for x in range(w)]
    return wa,common,crop(wa,ha,a),wb,common,crop(wb,hb,b)

def edge_map(width,height,gray,threshold=48):
    edges=bytearray(width*height)
    def px(x,y):return gray[y*width+x] if 0<=x<width and 0<=y<height else gray[min(max(y,0),height-1)*width+min(max(x,0),width-1)]
    for y in range(1,height-1):
        for x in range(1,width-1):
            gx=(-px(x-1,y-1)+px(x+1,y-1)-2*px(x-1,y)+2*px(x+1,y)-px(x-1,y+1)+px(x+1,y+1))
            gy=(-px(x-1,y-1)-2*px(x,y-1)-px(x+1,y-1)+px(x-1,y+1)+2*px(x,y+1)+px(x+1,y+1))
            if math.sqrt(gx*gx+gy*gy)>=threshold*4:edges[y*width+x]=1
    return edges

def dilate(width,height,edges,radius):
    if radius<=0:return edges
    result=bytearray(width*height); points=[(dx,dy) for dy in range(-radius,radius+1) for dx in range(-radius,radius+1) if dx*dx+dy*dy<=radius*radius]
    for y in range(height):
        for x in range(width):
            if edges[y*width+x]:
                for dx,dy in points:
                    xx,yy=x+dx,y+dy
                    if 0<=xx<width and 0<=yy<height:result[yy*width+xx]=1
    return result

def write_png(path:Path,width,height,rgb:bytes):
    def chunk(kind,data):return struct.pack(">I",len(data))+kind+data+struct.pack(">I",zlib.crc32(kind+data)&0xffffffff)
    rows=b"".join(b"\x00"+rgb[y*width*3:(y+1)*width*3] for y in range(height))
    ihdr=struct.pack(">IIBBBBB",width,height,8,2,0,0,0)
    path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(PNG_SIG+chunk(b"IHDR",ihdr)+chunk(b"IDAT",zlib.compress(rows,9))+chunk(b"IEND",b""))

def compare(original,clone,output=None,tolerance=2,threshold=48,mode="layout",normalize_width=480,pixel_tolerance=8):
    wa,ha,a=read_png(Path(original));wb,hb,b=read_png(Path(clone))
    if normalize_width:
        wa,ha,a=_resize_gray(wa,ha,a,normalize_width);wb,hb,b=_resize_gray(wb,hb,b,normalize_width)
        wa,ha,a,wb,hb,b=_shared_center_crop(wa,ha,a,wb,hb,b)
    elif (wa,ha)!=(wb,hb):
        raise PNGError(f"screenshots must have matching dimensions unless normalization is enabled; got {wa}x{ha} and {wb}x{hb}")
    if wa!=wb or ha!=hb:raise PNGError("normalization failed to produce comparable dimensions")
    if mode=="pixel":
        diffs=[abs(x-y) for x,y in zip(a,b)];matched=sum(1 for d in diffs if d<=pixel_tolerance)
        score=matched/len(diffs)*100 if diffs else 100.0
        result={"pixel_similarity_percent":round(score,1),"mean_absolute_luma_error":round(sum(diffs)/len(diffs),3) if diffs else 0,
                "pixels_within_tolerance":matched,"pixels_total":len(diffs),"pixel_tolerance":pixel_tolerance}
        edge_a=edge_b=None
    elif mode=="layout":
        edge_a=edge_map(wa,ha,a,threshold);edge_b=edge_map(wb,hb,b,threshold)
        da=dilate(wa,ha,edge_a,tolerance);db=dilate(wb,hb,edge_b,tolerance)
        ca=sum(edge_a);cb=sum(edge_b)
        if ca==0 and cb==0:precision=recall=score=100.0
        elif ca==0 or cb==0:precision=recall=score=0.0
        else:
            matched_a=sum(1 for i,v in enumerate(edge_a) if v and db[i]);matched_b=sum(1 for i,v in enumerate(edge_b) if v and da[i])
            precision=matched_b/cb*100;recall=matched_a/ca*100;score=2*precision*recall/(precision+recall) if precision+recall else 0
        result={"layout_similarity_percent":round(score,1),"edge_precision_percent":round(precision,1),"edge_recall_percent":round(recall,1),
                "source_edges":ca,"clone_edges":cb,"tolerance_px":tolerance,"threshold":threshold}
    else:raise ValueError("mode must be 'layout' or 'pixel'")
    if output and mode=="layout":
        data=bytearray(wa*ha*3)
        for i in range(wa*ha):
            if edge_a[i] and edge_b[i]:color=(230,230,230)
            elif edge_a[i]:color=(255,72,72)
            elif edge_b[i]:color=(64,210,255)
            else:color=(18,18,18)
            data[i*3:i*3+3]=bytes(color)
        write_png(Path(output),wa,ha,bytes(data))
    elif output and mode=="pixel":
        data=bytearray()
        for x,y in zip(a,b):
            d=abs(x-y);data.extend((min(255,d*3),max(0,255-d*3),min(255,d*3)))
        write_png(Path(output),wa,ha,bytes(data))
    result.update({"width":wa,"height":ha,"mode":mode,"normalization":f"nearest-neighbour width={normalize_width}; shared-height center crop" if normalize_width else "none",
                   "method":"standard-library PNG decoder + edge-map F1" if mode=="layout" else "standard-library PNG decoder + grayscale pixel tolerance",
                   "caveat":"diagnostic only; compare matched user-visible states and viewport conditions; not behavioural parity or approval"})
    return result

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("original",type=Path);p.add_argument("clone",type=Path)
    p.add_argument("--out",type=Path);p.add_argument("--json",action="store_true");p.add_argument("--mode",choices=["layout","pixel"],default="layout")
    p.add_argument("--tolerance",type=int,default=2);p.add_argument("--threshold",type=int,default=48);p.add_argument("--pixel-tolerance",type=int,default=8)
    p.add_argument("--normalize-width",type=int,default=480,help="set 0 to require equal native dimensions")
    p.add_argument("--fail-under",type=float,help="exit nonzero below this similarity score")
    args=p.parse_args(argv)
    try:
        if args.tolerance<0 or args.threshold<1 or args.pixel_tolerance<0 or args.normalize_width<0:raise ValueError("tolerance values must be non-negative and threshold > 0")
        result=compare(args.original,args.clone,args.out,args.tolerance,args.threshold,args.mode,args.normalize_width,args.pixel_tolerance)
        key="layout_similarity_percent" if args.mode=="layout" else "pixel_similarity_percent"
        print(json.dumps(result,indent=2) if args.json else f"{args.mode.title()} similarity diagnostic: {result[key]:.1f}% ({result['width']}x{result['height']})")
        if args.fail_under is not None and result[key]<args.fail_under:return 1
        return 0
    except (OSError,RuntimeError,ValueError) as exc:print(f"ERROR: {exc}",file=sys.stderr);return 2
if __name__=="__main__":raise SystemExit(main())
