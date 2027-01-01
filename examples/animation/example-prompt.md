# Example — cinematic 3D animation

```text
Gunakan /ryu-animation.
Buat cinematic 10 detik, 24 fps, 1920x1080: seorang penjelajah berdiri di atas gedung saat badai, lalu melihat seekor drone menyala di kejauhan.

Kebutuhan:
- Gunakan shot establishing, medium reaction, dan close-up detail drone.
- Idle motion halus pada penjelajah, reaction beat pada momen drone menyala.
- Camera orbit pendek untuk reveal, camera shake kecil hanya saat sambaran petir.
- Lightning flicker memakai jadwal event deterministik.
- PBR material dan PBR texture dipisah: material setup + pemeriksaan map/color-space.
- Volumetric light, rain particles, dan atmospheric scattering secukupnya.
- Motion blur, emissive bloom, dan color grading hanya setelah blocking dan exposure stabil.

Periksa engine yang tersedia lebih dulu. Buat scene editable dan preview render. Laporkan file, command render, frame range, dan hasil validasi sebenarnya.
```
