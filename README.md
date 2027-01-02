<div align="center">

  <img src="assets/banner.png" alt="3D Engineering" width="100%">

# 3D Engineering

**A practical toolkit for 3D production and clean-room product reconstruction**

**Versi:** 1.7.0  
Agent Skills · MIT License

**By Ryukinnn**

</div>

3D Engineering adalah kumpulan Agent Skill untuk membantu AI agent bekerja pada empat jalur yang berbeda: produksi animasi 3D, pengembangan game 3D, pembuatan aset melalui Blender, dan rekonstruksi aplikasi dengan pendekatan clean-room.

Setiap skill punya ruang kerja dan tanggung jawab sendiri. Tujuannya sederhana: pekerjaan diarahkan ke tool yang tepat, hasilnya bisa diperiksa, dan batas kemampuan tidak disamarkan oleh janji otomatisasi.

## Skills

| Skill | ID | Fokus |
|---|---|---|
| **RyuAnimation** | `ryu-animation` | Animasi karakter dan objek, cinematic, impact/hit reaction, anticipation, physics-based motion, shockwave, debris, dust, ground cracking, destruction, camera work, VFX, compositing, dan render video. |
| **RyuGames3D** | `ryu-games-3d` | Game 3D/2.5D interaktif: gameplay systems, player controller, physics, collision, world building, runtime VFX, UI, optimisasi, dan build. |
| **RyuDesignBlender** | `ryu-design-blender` | Modeling dan sculpting, retopology, UV, PBR materials, character creation, armature, skin weights, rigging, props, weapons, serta VFX assets. |
| **RyuClone** | `ryu-clone` | Analisis produk dan rekonstruksi aplikasi secara clean-room: feature mapping, architecture, design system, implementation, backend, testing, parity, feedback, dan release preparation. |

Empat entry point publik: `/RyuAnimation`, `/RyuGames3D`, `/RyuDesignBlender`, dan `/RyuClone`. RyuClone menjalankan sebelas fase internal dalam satu skill; fase-fase tersebut bukan slash command tambahan.

## Instalasi (mulai di sini)

Pengguna baru **tidak perlu meng-clone repository, mengunduh ZIP, atau mencari folder skill secara manual**. Pasang skill langsung dari GitHub memakai GitHub CLI. Satu perintah memasang keempat skill sekaligus; panduan lengkap, pembaruan, fallback Codex, dan pemecahan masalah ada di [Install from GitHub](docs/INSTALL-FROM-GITHUB.md).

Butuh GitHub CLI **v2.91.0 atau lebih baru** (fitur `gh skill` masih berstatus public preview). Contoh instalasi global untuk Codex:

```bash
gh skill install Ryukinnn/3d-engineering --all --allow-hidden-dirs --agent codex --scope user
```

Pilih satu perintah sesuai host yang kamu gunakan. `--scope user` memasang skill untuk akun pengguna; ganti menjadi `--scope project` bila hanya ingin memasang di workspace/repository aktif. `--all` memasang keempat skill, sedangkan `--allow-hidden-dirs` diperlukan karena sumber skill berada di `.agents/skills/`.

| Host | ID agent untuk installer | Pemanggilan skill native |
|---|---|---|
| Codex | `codex` | `$ryu-animation`, `$ryu-games-3d`, `$ryu-design-blender`, `$ryu-clone` |
| Claude Code | `claude-code` | `/ryu-animation`, `/ryu-games-3d`, `/ryu-design-blender`, `/ryu-clone` |
| Antigravity | `antigravity` | `/ryu-animation`, `/ryu-games-3d`, `/ryu-design-blender`, `/ryu-clone` |
| OpenCode | `opencode` | `@ryu-animation`, `@ryu-games-3d`, `@ryu-design-blender`, `@ryu-clone` |

**Khusus Codex:** jika GitHub CLI tidak tersedia atau tidak sesuai dengan lingkungan, Codex juga memiliki skill bawaan `$skill-installer`. Minta skill tersebut memasang empat skill dari repository GitHub ini, dengan ID `ryu-animation`, `ryu-games-3d`, `ryu-design-blender`, dan `ryu-clone`. Jalur ini tetap mengikuti izin jaringan dan penulisan file dari host; bukan mekanisme untuk melewati sandbox.

`gh skill install` memasang skill native, bukan alias command kustom `/RyuAnimation` dan sejenisnya. Alias uppercase Claude Code/OpenCode tetap disediakan untuk penggunaan repository dan installer proyek. Instalasi remote tidak memerlukan alias tersebut.

**Memperbarui instalasi yang sudah ada:** tinjau perubahan lokal terlebih dahulu. Bila skill sebelumnya dipasang melalui GitHub CLI dan memiliki metadata sumber, gunakan `gh skill update`. Untuk mengganti instalasi lama yang tidak memiliki metadata sumber, jalankan ulang perintah instalasi dengan `--force` hanya setelah menyetujui bahwa file inti skill yang ada akan ditimpa. Jangan gunakan `--force` tanpa meninjau perubahan lokal.

Jika agent menolak eksekusi terminal, jangan beralih otomatis ke full clone dan jangan meminta pengguna menyediakan path lokal. Minta izin menjalankan perintah remote install yang spesifik bila host menyediakan mekanisme persetujuan; jika kebijakan host tetap melarangnya, jelaskan batasan itu dan gunakan UI instalasi resmi yang tersedia. Skill tidak dapat melewati kebijakan sandbox host.



**Verifikasi instalasi:** setelah perintah selesai, jalankan:

```bash
gh skill list --agent codex --scope user
```

Ganti `codex` dan `user` sesuai host serta scope yang dipilih. Pastikan daftar menampilkan empat ID: `ryu-animation`, `ryu-games-3d`, `ryu-design-blender`, dan `ryu-clone`. Perintah daftar resmi: [`gh skill list`](https://cli.github.com/manual/gh_skill_list).


## Memilih skill yang tepat

- **Membuat film pendek, cinematic, trailer, atau animasi 3D?** Mulai dari `/RyuAnimation`.
- **Membuat game yang bisa dimainkan?** Gunakan `/RyuGames3D`.
- **Membuat atau menyiapkan karakter, creature, senjata, props, rig, atau efek sebagai aset?** Gunakan `/RyuDesignBlender`.
- **Menganalisis dan membangun alternatif sebuah aplikasi atau produk digital?** Gunakan `/RyuClone`.

Untuk pekerjaan 3D, skill akan menentukan engine atau tool yang sesuai dengan jenis output. Animasi dan game tidak otomatis diasumsikan sebagai proyek website atau browser. Pilihan engine ditentukan berdasarkan kebutuhan proyek; pilihan `Other` tersedia untuk toolchain khusus.

## Apa yang berubah di v1.7.0

### Sistem Impact Animation — 16 teknik khusus

RyuAnimation kini memiliki sistem khusus untuk rangkaian benturan dan kehancuran. Keenam belas tekniknya adalah:

1. Impact Animation
2. Impact Reaction
3. Hit Reaction
4. Anticipation & Follow-Through
5. Force & Weight Animation
6. Secondary Motion
7. Camera Shake
8. Shockwave Effect
9. Environmental Interaction
10. Debris Simulation
11. Dust Explosion
12. Ground Cracking
13. Pressure Wave Distortion
14. Object Displacement
15. Destruction Simulation
16. Secondary Impact Effect

Seluruh 16 teknik dievaluasi pada setiap tugas animasi. Ketika brief meminta pukulan, benturan, jatuh, landing, ledakan, knockback, tabrakan atau destruction, AI diarahkan untuk menerapkan seluruh 16 lapisan sebagai satu rangkaian yang saling terhubung dan mencatat objek, track, sistem, frame serta bukti implementasinya. Untuk animasi non-impact, AI tidak menyisipkan kehancuran yang tidak relevan; seluruh teknik tetap dievaluasi dan alasan tidak digunakannya dicatat.

Sistem ini membedakan reaksi tubuh karakter dari respons objek/lingkungan, shockwave yang terlihat dari distorsi refraksi, serta simulasi debris dari proses pecahnya struktur. Jika solver native tidak tersedia, AI diarahkan membuat alternatif keyframed/procedural/shader yang benar-benar terhubung ke scene—bukan mengklaim simulasi yang tidak dijalankan.

Dokumentasi: [Impact Animation v1.7.0](docs/IMPACT-ANIMATION-v1.7.md).

## Apa yang berubah di v1.6.0

### Produksi 3D berbasis bukti
Tiga skill produksi 3D kini memakai gerbang wajib: pemeriksaan proyek dan kemampuan host, design decision log berbasis referensi, evaluasi 38/38 teknik, blockout/greybox/animatic, implementasi pada artefak nyata, validasi berdasarkan jenis hasil, dan laporan akhir. Setiap teknik memiliki status, alasan, lokasi implementasi serta bukti. Teknik yang tidak relevan tidak dipaksakan; teknik relevan tidak boleh hanya disebut dalam rencana lalu diklaim selesai.

### Metode produksi resmi dan 2.5D
v1.6.0 memperluas workflow modeling, sculpting, retopology, UV/PBR, rigging/skinning, animasi, gameplay runtime, VFX, export dan round-trip QA dengan rujukan primer Blender, Unreal Engine, Unity, Godot serta spesifikasi Khronos glTF. Dukungan dokumentasi bukan bukti bahwa tool/plugin terpasang; skill wajib memeriksa versi dan kondisi proyek.

2.5D memiliki workflow tersendiri: sprite/flipbook di dunia 3D, fixed-plane gameplay, cutout rigs, billboard, karakter 2D dengan props 3D, hybrid 2D/3D, dan 3D-to-sprite. Kamera, depth plane, sorting, collision proxy, lighting, shadow, alpha, dan animasi harus didefinisikan serta diuji.

### Tidak ada klaim otomatis tanpa bukti
Keempat skill dinaikkan ke metadata 1.6.0. RyuClone tetap fokus pada clean-room product reconstruction dan tidak dipaksa memakai katalog 3D. Agent Skill tidak dapat mengalahkan kebijakan host atau menjamin kepatuhan 100%, tetapi instruksinya kini menuntut bukti dan mengungkapkan blocker secara terbuka.

Dokumentasi utama: [Evidence-gated execution](docs/TECHNIQUE-EXECUTION-v1.6.md), [3D production methods](docs/3D-PRODUCTION-METHODS-v1.6.md), [2.5D production](docs/2.5D-PRODUCTION-v1.6.md), dan [official reference index](docs/OFFICIAL-3D-REFERENCES-v1.6.md).

### Penalaran mendalam, riset internet dan default real-life

Untuk proyek 3D baru, arah visual default diperkuat menjadi **natural real-life / photorealistic** kecuali pengguna meminta gaya lain. AI diarahkan untuk meneliti referensi visual dunia nyata dan dokumentasi teknis resmi melalui browser/search yang tersedia, mencatat sumber dan tanggalnya, membandingkan pendekatan, menguji asumsi lewat blockout/greybox/animatic, lalu melakukan self-review sebelum menyelesaikan project.

Dokumen v1.6.0 menambahkan protokol penalaran bertahap dan adversarial QA. "Penalaran tak terbatas" tidak dijanjikan secara harfiah; yang ditingkatkan adalah kedalaman analisis sesuai kompleksitas, pembuktian keputusan, iterasi, dan pelaporan keterbatasan. Bila akses internet tidak tersedia, AI harus mengatakannya dan tidak boleh mengarang referensi. Gaya eksplisit pengguna tetap menjadi prioritas. Default real-life berlaku untuk produksi 3D; RyuClone tidak dipaksa menjadikan UI aplikasi photorealistic.

Dokumentasi tambahan: [Deep reasoning & internet research](docs/DEEP-REASONING-AND-RESEARCH-v1.6.md), [Real-world visual standard](docs/REAL-WORLD-VISUAL-STANDARD-v1.6.md), dan [Impact Animation v1.7.0](docs/IMPACT-ANIMATION-v1.7.md).

## Apa yang berubah di v1.5.0

### Empat skill dengan batas produksi yang lebih jelas

v1.5.0 mempertahankan dua skill produksi 3D sebelumnya dan menambahkan RyuDesignBlender serta RyuClone. Blender asset authoring, cinematic production, dan gameplay runtime dipisahkan agar tanggung jawabnya tidak saling tumpang tindih.

### Katalog 38 teknik 3D

Seluruh **28 teknik unik** dari katalog sebelumnya dipertahankan. Sepuluh teknik tambahan memperluas cakupan material, lighting, scattering, air, dan post-processing:

1. Procedural Noise
2. Softbox Key Light
3. Bump Mapping
4. Instance Scattering
5. Roughness Variation
6. Water Refraction
7. Practical Lights
8. Volumetric Steam
9. Depth of Field
10. Bloom + Color Grade

Untuk setiap tugas yang relevan, RyuAnimation, RyuGames3D, dan RyuDesignBlender mengevaluasi katalog teknik, lalu menerapkan teknik yang memang mendukung hasil. Status dan alasan dicatat dalam `technique-coverage.md` sebagai `APPLIED`, `NOT_APPLICABLE`, `UNAVAILABLE`, atau `DEFERRED`. Tidak semua teknik cocok untuk setiap proyek, dan status `APPLIED` seharusnya didukung bukti implementasi. RyuClone menggunakan matriks fitur dan bukti tersendiri.

### VFX yang mengikuti kebutuhan produksi

Panduan VFX mencakup antara lain weapon trails dan slashes, hit impacts, magic, energy projectiles, explosions, lightning, fire, smoke, steam, shockwaves, debris, portals, shields, dissolve, holograms, dan environmental effects.

Pembagian tanggung jawabnya tetap spesifik: RyuDesignBlender menyiapkan aset VFX, RyuAnimation menangani kebutuhan shot dan cinematic, sedangkan RyuGames3D menangani efek yang berjalan di runtime game.

### Pemantauan task

Protokol watchdog menyediakan pencatatan task, deduplication, heartbeat, dan pemeriksaan berkala dengan interval target 60 detik. Pemantauan hanya berjalan jika host AI dan lingkungan eksekusi mengizinkan proses watcher tetap aktif. Ini bukan jaminan bahwa semua error pada aplikasi eksternal dapat dideteksi atau diperbaiki otomatis.



Dokumentasi v1.7.0:
- docs/IMPACT-ANIMATION-v1.7.md

Dokumentasi v1.6.0:
- `docs/TECHNIQUE-EXECUTION-v1.6.md`
- `docs/3D-PRODUCTION-METHODS-v1.6.md`
- `docs/2.5D-PRODUCTION-v1.6.md`
- `docs/OFFICIAL-3D-REFERENCES-v1.6.md`

## Target visual dan batas kemampuan

Untuk pekerjaan visual, photorealism menjadi arah default bila sesuai dengan brief. **4K UHD (3840 × 2160) dan rasio 16:9 adalah target output**, bukan jaminan otomatis. Hasil akhir bergantung pada engine, aset, model AI, hardware, render settings, dan kemampuan host yang digunakan.

Agent Skill memberi instruksi, workflow, pemeriksaan, dan helper tools. Skill tidak menggantikan Blender atau game engine, tidak menjamin seluruh proyek selesai tanpa intervensi, dan tidak dapat menjalankan aplikasi yang tidak tersedia di lingkungan kerja.

## Dukungan AI agent

Repository menyediakan skill portable di `.agents/skills/` dan konfigurasi pemanggilan untuk host yang didukung. Gunakan mekanisme native host karena bentuk pemanggilan dapat berbeda. Tabel di bawah mempertahankan alias command lokal yang disediakan repository; untuk instalasi remote melalui `gh skill install`, gunakan nama skill native pada tabel instalasi di atas. Claude Code dan OpenCode memiliki kedua jalur tersebut.

| AI agent | Animasi | Game | Blender Design | Clone |
|---|---|---|---|---|
| Claude Code | `/RyuAnimation` | `/RyuGames3D` | `/RyuDesignBlender` | `/RyuClone` |
| Codex | `$ryu-animation` | `$ryu-games-3d` | `$ryu-design-blender` | `$ryu-clone` |
| Antigravity | `/ryu-animation` | `/ryu-games-3d` | `/ryu-design-blender` | `/ryu-clone` |
| OpenCode | `/RyuAnimation` | `/RyuGames3D` | `/RyuDesignBlender` | `/RyuClone` |

## Integrasi dan toolchain

| Tool / layanan | Peran dalam workflow |
|---|---|
| **Blender** | DCC utama untuk modeling, sculpting, UV, materials, rigging, animation, dan rendering sesuai kebutuhan. |
| **Meshy.ai** | Integrasi opsional untuk membantu generasi aset 3D; hasil tetap perlu diperiksa dan disiapkan. |
| **Sculta** | Integrasi opsional untuk geometri parametrik dan hard-surface; bukan pengganti Blender untuk seluruh pekerjaan DCC. |
| **HyperFrames** | Opsional untuk video finishing dan workflow komposisi/editing yang didukung. |
| **Stitch** | Opsional untuk eksplorasi desain UI; bukan pengganti implementasi UI di dalam game engine. |
| **Game engines** | Menangani gameplay, input, physics runtime, game logic, dan deployment game. Engine dipilih sesuai kebutuhan proyek. |

Integrasi opsional tidak wajib untuk menggunakan empat skill utama. Binary, akun, API key, dan konfigurasi eksternal hanya tersedia jika dipasang atau dihubungkan secara terpisah.

## RyuClone dan pendekatan clean-room

RyuClone membantu mempelajari perilaku dan alur produk dari sumber publik atau akses yang memang diizinkan, menyusun feature map, lalu membangun implementasi alternatif dengan arsitektur dan aset sendiri. Workflow-nya terinspirasi dari pola kerja proyek `replica-skill` berlisensi MIT, tetapi implementasi dalam repository ini berdiri sendiri; ini bukan salinan literal repository upstream.

Clean-room berarti tidak menyalin source code, aset, logo, teks, private API, atau melewati autentikasi dan pembatasan akses. Pengguna tetap perlu memastikan hak dan izin atas materi yang digunakan.

## Struktur repository

```text
3d-engineering/
├── .agents/skills/
│   ├── ryu-animation/
│   ├── ryu-games-3d/
│   ├── ryu-design-blender/
│   └── ryu-clone/
├── .claude/commands/
├── .opencode/commands/
├── docs/
├── scripts/
├── tests/
├── README.md
├── CHANGELOG.md
└── LICENSE
```

Setiap skill memiliki `SKILL.md` sebagai entry point, dengan references, templates, dan scripts tambahan bila diperlukan.

## Instalasi dan validasi

Untuk pengguna umum, mulai dari [instalasi langsung GitHub](docs/INSTALL-FROM-GITHUB.md). Installer Bash/PowerShell di bawah ini ditujukan untuk maintainer atau pengguna yang **sudah** memiliki salinan repository di workspace; ini bukan prasyarat instalasi.

Validasi paket dari root repository:

```bash
python scripts/validate.py
python scripts/validate-v1.4.py
python scripts/validate-v1.5.py
python -m unittest discover -s tests -v
```

Dokumentasi teknis v1.5.0:

- `docs/TECHNIQUE-EXPANSION-v1.5.md`
- `docs/TECHNIQUE-AUTO-APPLICATION-v1.5.md`
- `docs/VFX-PRODUCTION-v1.5.md`
- `docs/PLATFORM-SUPPORT-v1.5.md`
- `docs/TASK-MONITORING-v1.5.md`
- `docs/RUNTIME-ADAPTERS-v1.5.md`
- `docs/AUDIT-VERIFICATION-v1.5.md`

## Prinsip proyek

- Pertahankan empat entry point publik dan batas tanggung jawab setiap skill.
- Pilih tool berdasarkan output yang diminta, bukan asumsi bahwa semua pekerjaan 3D berjalan di browser.
- Jangan menyebut target render, integrasi, atau pemeriksaan sebagai hasil yang sudah tercapai tanpa bukti.
- Catat keterbatasan lingkungan dan hal yang masih perlu dikerjakan secara terbuka.
- Utamakan hasil yang bisa diperiksa daripada klaim otomatisasi.

---

**3D Engineering v1.7.0** · Built by Ryukinnn.
