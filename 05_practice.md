# 05 — Uygulama: Mini görev takip programı

Bu depodaki `src/main.py` dosyası küçük bir görev listesi uygulamasıdır.

## Görev 1 — İlk commit

```bash
git status
git add README.md src/
git commit -m "Eğitim başlangıç dosyalarını ekle"
```

## Görev 2 — Özellik branch'i

1. `git switch -c gorev-tarihi` komutuyla yeni dal açın.
2. `src/main.py` dosyasına göreve tarih ekleyen bir özellik ekleyin.
3. Programı çalıştırıp test edin.
4. Değişikliği commit edin.

## Görev 3 — GitHub'a gönderin

```bash
git push -u origin gorev-tarihi
```

GitHub'da Pull Request açın. PR açıklamasında ne eklediğinizi ve nasıl test ettiğinizi yazın.

## Görev 4 — İnceleme

Bir arkadaşınızdan PR'ınızı incelemesini isteyin. Geri bildirim gelirse yeni commit gönderin. Sonrasında PR'ı birleştirin.

## Ek görevler

- `src/main.py` içine görev silme özelliği ekleyin.
- Boş görev girildiğinde kullanıcıya anlaşılır uyarı gösterin.
- `tests/` klasörü açıp en az iki test yazın.
- Bir Issue oluşturup tamamladığınız PR ile ilişkilendirin.
