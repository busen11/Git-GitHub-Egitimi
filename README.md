# Git ve GitHub Uygulamalı Eğitim

Bu depo, Git'i sıfırdan öğrenmek ve GitHub üzerinde ekip çalışmasının temel akışını uygulamak için hazırlanmıştır. Komutları kendi bilgisayarınızda çalıştırın; örnek proje üzerinden commit, branch, merge ve uzak depoya gönderme adımlarını deneyin.

## İçerik

| Sıra | Dosya | Konu |
|---|---|---|
| 1 | `lessons/01_git_basics.md` | Git nedir, init, status, add, commit, log |
| 2 | `lessons/02_github_remote.md` | GitHub deposu, remote, push, clone, pull |
| 3 | `lessons/03_branch_merge.md` | Branch, merge ve çatışma çözme |
| 4 | `lessons/04_collaboration.md` | Pull Request, Issue ve ekip akışı |
| 5 | `lessons/05_practice.md` | Baştan sona uygulama ve görevler |
| `src/` | Çalıştırılabilir mini Python projesi | Git ile takip edilecek örnek kod |

## Gereksinimler

- Git: https://git-scm.com/downloads
- GitHub hesabı: https://github.com
- Python 3.10+ (yalnızca örnek Python projesini çalıştırmak için)
- Bir terminal (Windows PowerShell, macOS Terminal veya Linux terminali)

Git kurulumunu kontrol edin:

```bash
git --version
```

## Hızlı başlangıç

```bash
# Depoyu bilgisayarınıza indirin
# GitHub sayfasında Code > HTTPS adresini kopyalayın.
git clone https://github.com/KULLANICI_ADI/git-github-egitimi.git
cd git-github-egitimi

# Örnek uygulamayı çalıştırın
python src/main.py

# Depo durumunu inceleyin
git status
```

## Eğitim akışı

1. `lessons/01_git_basics.md` dosyasını takip ederek yerel depo oluşturun.
2. Bir dosyayı değiştirin, `git diff` ile farkı inceleyin ve commit oluşturun.
3. GitHub'da boş bir repo açıp `lessons/02_github_remote.md` adımlarını uygulayın.
4. Yeni branch açıp değişiklik yapın ve merge edin.
5. `lessons/05_practice.md` içindeki mini projeyi tamamlayın.

> Not: Git komutları terminalde çalıştırılır. Markdown ders dosyaları komutları ve beklenen sonuçları açıklar; örnek Python uygulaması ise Git ile sürümlenecek çalışma dosyasıdır.
