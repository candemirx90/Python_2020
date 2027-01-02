# Reel Studio

Bu dal yalnızca Instagram reel'leri içindir. Geçmişi `Python_2020` deposunun geri kalanından ayrıdır ve `main` ile birleştirilmez.

| Yer | Ne var |
|---|---|
| `KONULAR.md` | Her hafta önerilen konular ve hangisinin seçildiği |
| `FILMLER.md` | Bitmiş filmlerin listesi |
| `videos/` | Yeni filmler, her biri kendi klasöründe |
| `.claude/skills/` | Claude'un reel yaparken okuduğu tarifler. Başlangıç noktası: `reel-weekly` |
| `docs/`, `reports/` | Araçların lisansları ve kaynakları |

**Kullanmak için:** `Python_2020` deposunda yeni bir oturum açarken dal olarak `claude/reel-studio` seç ve "bu hafta ne çekelim" yaz.

**Gerekenler:** Node 22.19+, FFmpeg, Chromium ve `uv`. Ses tanıma için `pip install -r requirements-video.txt`.

Araçların geldiği sürümler `docs/*/manifest.json` dosyalarında yazar.
