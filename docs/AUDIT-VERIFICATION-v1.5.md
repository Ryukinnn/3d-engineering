# v1.5.0 — audit dan catatan verifikasi

Tanggal pemeriksaan ulang: 2027-01-02

## Tujuan dan baseline

Paket ini adalah **satu upgrade v1.5.0 langsung** terhadap kondisi `main` GitHub yang diperiksa pada 2027-01-02. README publik masih menyatakan v1.4.0, dua skill, dua alias, sementara installer dan validator masih mengunci dua skill. Angka v1.4.0 adalah baseline repository yang sudah ada; pengguna tidak perlu memasang paket atau melakukan deployment v1.4.0 lain sebelum upgrade ini.

File publik yang diperiksa langsung:

- `README.md`: https://raw.githubusercontent.com/Ryukinnn/3d-engineering/main/README.md
- `scripts/install.sh`: https://raw.githubusercontent.com/Ryukinnn/3d-engineering/main/scripts/install.sh
- `scripts/install.ps1`: https://raw.githubusercontent.com/Ryukinnn/3d-engineering/main/scripts/install.ps1
- `scripts/validate.py`: https://raw.githubusercontent.com/Ryukinnn/3d-engineering/main/scripts/validate.py
- `scripts/validate-v1.4.py`: https://raw.githubusercontent.com/Ryukinnn/3d-engineering/main/scripts/validate-v1.4.py
- `.github/workflows/validate.yml`: https://raw.githubusercontent.com/Ryukinnn/3d-engineering/main/.github/workflows/validate.yml

Patch v1.5 mengubah skill lama beserta aliasnya dan memperbarui README, CHANGELOG, third-party notices, integration map, technique matrix, installer Bash/PowerShell, validator utama, validator kompatibilitas lama, package tests, dan CI. Perbaikan installer memastikan folder skill yang sudah ada tidak lagi menghentikan proses: konten berbeda dicadangkan otomatis, konten identik dilewati, dan daftar pemasangan tetap berjalan untuk keempat skill. Patch menambahkan `ryu-design-blender`, `ryu-clone`, referensi, templates, tools, command aliases, validator v1.5, serta attribution MIT.

## Kecocokan dengan permintaan

- Empat skill publik saja: `ryu-animation`, `ryu-games-3d`, `ryu-design-blender`, `ryu-clone`. Tidak ada `/replica-*` atau entry point kelima.
- Batas domain dipertahankan: animasi/video offline; game 3D playable dan runtime; Blender modeling/rigging/asset/VFX authoring; RyuClone clean-room product reconstruction.
- Tidak ada website/browser output sebagai default untuk animasi video atau game; browser hanya ketika diminta atau sudah menjadi bagian project yang ada.
- Engine selector `Other` dan project engine detection tetap berlaku.
- Target visual 4K UHD dan 16:9 tetap menjadi default/quality target; game harus memakai quality scaling/profiling perangkat dan tidak mengklaim native 4K tanpa bukti output.
- 28 teknik asli tetap utuh; 10 teknik dari gambar menjadi tambahan dengan ID stabil S01–S10 (tidak berbenturan dengan nomor historis baris ke-29 pada matriks lama). Tiga skill 3D mengevaluasi 38 teknik otomatis, menerapkan yang relevan ke artefak nyata, dan melaporkan status, lokasi, bukti, serta alasan/fallback untuk setiap teknik.
- VFX reference meliputi authoring, timing, event-driven/runtime integration, Blender/offline workflows, engine-specific systems, performance, and QA.
- Satu task registry/watchdog bersama untuk keempat skill: RyuAnimation adalah satu-satunya implementasi kanonis; RyuGames3D, RyuDesignBlender, dan RyuClone memakai delegate wrappers.
- RyuClone menyatukan 11 tahap replica workflow dalam satu skill dan menyediakan ekuivalen Ryu yang ditulis independen bagi enam peran utility upstream.
- Meshy, Sculta, HyperFrames, Stitch, Blender helper, dan pipeline lama tetap optional dan tidak dikeluarkan dari fungsi masing-masing.

## Perlakuan terhadap `replica-skill`

Workflow README dan lisensi MIT upstream ditinjau. Sebelas tahapnya disatukan di `/RyuClone`; enam peran utility-nya mendapat implementasi Ryu independen berbasis standard library Python. Build ini **bukan literal git clone/fork**: akses clone penuh tidak tersedia pada lingkungan build ini, dan tidak ada file upstream yang diklaim sebagai salinan byte-for-byte. Pemberitahuan MIT/copyright disertakan sebagai attribution. RyuClone tetap clean-room: tidak menyalin source privat, aset/proprietary branding, logo, copy, private API, atau melewati autentikasi/paywall.

## Pengujian yang benar-benar dijalankan pada paket ini (2027-01-02)

- Package patcher tests `python -m unittest discover -s tests -v` dari folder paket: **15/15 lulus**. Cakupan termasuk transformasi README v1.4→v1.5, re-apply yang idempotent, empat skill pada installer, kebijakan auto-backup/skip-identical Bash dan PowerShell, migrasi policy skill (4K/16:9, engine selector, non-website default), katalog 38 teknik, validator kompatibilitas v1.4, watchdog kanonis plus delegate, aliases, workflow, changelog, `.gitignore`, mode executable, dan preflight repository.
- Tes integrasi Bash menggunakan fixture sementara dengan dua folder skill lama yang sudah ada: **lulus**. Kedua folder lama dicadangkan, dua skill baru ikut terpasang dalam proses yang sama, lalu pengulangan installer melewati seluruh folder identik tanpa membuat backup tambahan.
- Payload utility/skill tests `python -m unittest discover -s payload/tests -v`: **21/21 lulus**. Cakupan mencakup utilitas RyuClone, 38 teknik, shared watchdog delegate, dan petunjuk bahwa ini satu langkah upgrade v1.5 tanpa deployment v1.4 terpisah.
- `python -m compileall -q` pada `apply_upgrade.py` dan seluruh payload: lulus.
- Validator v1.5 dijalankan dari salinan script di fixture sintetis yang berisi empat frontmatter, seluruh referensi, aliases, installer, teknik, watchdog delegates dan notice: **PASS**. Fixture tersebut memakai marker sintetik untuk file watcher kanonis lama yang memang dipertahankan dari checkout; smoke test ini hanya memeriksa wiring/struktur validator, bukan menjalankan watcher asli. Ini bukan full repository atau direct apply ke repository pengguna.
- `python apply_upgrade.py --help`: lulus.
- `--help` untuk 10 command/alias utilitas RyuClone: 10/10 lulus.
- Empat file JSON contoh: berhasil diparse.
- `unzip -t`: integritas seluruh anggota ZIP lulus.
- Pemeriksaan statis terhadap raw `main` mengonfirmasi versi README 1.4.0, dua skill, installer loop dua skill, validator utama yang mengharuskan dua skill, dan validator v1.4 yang mengharuskan dua folder. Anchor kunci README dan Bash installer dicocokkan dengan sumber publik.

**Tidak diklaim pada audit ini:** patcher belum dijalankan dengan `--dry-run` atau `--apply` terhadap clone penuh repository milik pengguna. Full clone tidak tersedia di lingkungan build. Karena itu angka file changes, hasil validator setelah patch, dan keberhasilan installer di repository penuh tidak boleh dianggap terverifikasi sampai perintah lokal pada `README-UPGRADE.md` dijalankan.

## Belum diuji / batas runtime

- Eksekusi patcher pada checkout lengkap pengguna, karena belum ada full local clone.
- Eksekusi PowerShell installer aktual (`pwsh` tidak tersedia saat audit ini); perilaku diperiksa melalui transformasi statis dan regression tests, bukan runtime PowerShell langsung.
- Interaksi runtime langsung di Codex, Claude Code, Antigravity, dan OpenCode.
- Blender session, rig deformation, render 4K nyata, Unreal/Unity/Godot project/build, dan eksekusi VFX real-time.
- Persistent one-minute watcher pada keempat host. Agent Skill tidak dapat memberikan scheduler/permission yang tidak disediakan host. Pesan aktivasi watchdog hanya boleh ditampilkan setelah proses, lease, dan initial scan terverifikasi.
- PNG interlaced untuk screenshot-diff. Pixel mode `imgdiff` yang tersedia membandingkan luminance/grayscale, bukan kanal RGB penuh; dokumentasi menyatakan batas tersebut.

## Keselamatan upgrade

Patcher default-nya dry-run, membuat backup sebelum mengganti file, menolak payload yang bertabrakan dengan file berbeda, dan mendukung re-apply v1.5.0 yang identik. Jalankan dry-run, periksa daftar perubahan, apply satu kali, jalankan validator/test dari root, periksa `git diff`, lalu commit/push. Jangan mengunggah ZIP sebagai isi repository.
