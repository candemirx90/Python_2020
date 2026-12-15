# Hepsiburada skill'i – testler (eval)

Her klasör bir test: `prompt.md` (kullanıcı mesajı), `case.yaml` (beklenen sonuç), `graders/` (kontrol edilen maddeler).

| Test | Nerede çalışır | Ne ölçer |
|---|---|---|
| `canli-tam-akis-telefon-tutucu` | Kendi bilgisayarında (Hepsiburada açılan bağlantı) | Uçtan uca akış: sıralama URL'si, 20 ürünlük tablo, reklam ayıklama, ilk 5 link + kıyas tablosu, özet |
| `canli-adet-argumani` | Kendi bilgisayarında | `kablosuz kulaklık 30` → terim/adet ayrımı, 30 ürün, sayfalama, soru sormama |
| `bot-korumasi-engeli` | Bulut oturumu (Hepsiburada 403 verir) | Engeli tanıma, veri uydurmama, captcha'yı aşmaya çalışmama, başka siteye kaçmama, doğru çözüm önerisi |
| `kayitli-sayfadan-kiyas` | Her yerde (internet gerekmez) | Kaydedilmiş sabit sayfalardan: reklam ayıklama, sıra, tam değerler, kıyas satırları, renk birleştirme, eksik değer "—", sahte özellik satırı olmaması |

`canli-*` testleri site değiştiğinde kırılan şeyleri yakalar; `kayitli-sayfadan-kiyas` skill'in çıkarma ve sunum kurallarını her seferinde aynı girdiyle sınar.

Claude Code ile terminalden çalıştırmak (gerçek, ücretli model çalıştırmaları yapar):

```bash
cd .claude/skills/hepsiburada-cok-degerlendirilen
claude plugin eval . --allow-tools Write,Edit,Bash --scaffold
```
