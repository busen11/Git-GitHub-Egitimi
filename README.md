# Git ve GitHub Uygulamalı Eğitim

Bu repo, sıfırdan Git ve GitHub öğrenmek için küçük bir Python projesi üzerinden hazırlanmıştır.

## İçerik
- Git nedir, GitHub nedir? (kavramlar)
- `git init`, `status`, `add`, `commit`, `log`
- `.gitignore`, branch, merge ve conflict
- GitHub'a push, clone, pull
- Pull Request, Issue ve README

## Başlangıç
Python 3.10+ önerilir.
```bash
python src/hello.py
```

## Eğitmen akışı
1. `git init` ile klasörü repository yapın.
2. `git status` çıktısını gösterin.
3. `git add README.md src/hello.py` ve `git commit -m "İlk commit"` yapın.
4. `src/hello.py` dosyasını değiştirip yeni commit oluşturun.
5. `git switch -c feature/selamlama` ile branch açın.
6. Branch üzerinde değişiklik yapıp commit edin, ana branch'e merge edin.
7. GitHub'da repo oluşturup remote ekleyin ve push edin.
8. İkinci katılımcıyla Pull Request ve Issue örneği yapın.

## Örnek komutlar
```bash
git init
git status
git add .
git commit -m "İlk commit"
git log --oneline
git branch
git switch -c feature/yeni-mesaj
# dosyayı değiştirip commit edin
git add . && git commit -m "Mesaj güncellendi"
git switch main
git merge feature/yeni-mesaj
```

> Ana branch adı `main` değilse `git branch -M main` ile adlandırabilirsiniz.

## GitHub'a bağlama
GitHub üzerinde boş bir repo açtıktan sonra:
```bash
git remote add origin https://github.com/KULLANICI/REPO.git
git branch -M main
git push -u origin main
```
Repo klonlamak:
```bash
git clone https://github.com/KULLANICI/REPO.git
```

## Mini alıştırmalar
- Mesajı kullanıcıdan alacak şekilde `src/hello.py` dosyasını değiştir.
- `feature` branch'inde farklı bir değişiklik yap.
- İki branch'te aynı satırı değiştirerek merge conflict üret ve birlikte çöz.
- GitHub Issue açıp çözüm için branch ve Pull Request oluştur.
