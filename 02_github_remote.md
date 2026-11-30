# 02 — GitHub ve uzak depo

## GitHub'da depo oluşturma

1. GitHub'da **New repository** seçin.
2. Depoya `git-github-egitimi` adını verin.
3. Bu yerel klasörü yükleyecekseniz GitHub'da README, lisans veya `.gitignore` dosyasını yeniden oluşturmayın; mevcut dosyalarla çakışma yaşamamak için boş repo oluşturun.
4. HTTPS bağlantısını kopyalayın.

## Yerel depoyu GitHub'a bağlama

Proje klasöründe:

```bash
git remote add origin https://github.com/KULLANICI_ADI/git-github-egitimi.git
git remote -v
git branch -M main
git push -u origin main
```

`origin`, uzak depo için kullanılan yaygın addır. `-u`, yerel `main` dalını uzak `main` dalıyla ilişkilendirir.

## Başka bilgisayara klonlama

```bash
git clone https://github.com/KULLANICI_ADI/git-github-egitimi.git
cd git-github-egitimi
```

## Uzak değişiklikleri alma

```bash
git pull
```

`git pull`, uzak depodaki yeni commit'leri yerel dalınıza getirir ve birleştirir. Push yapmadan önce ekip arkadaşlarının değişikliklerini almak iyi bir alışkanlıktır.

## Sık karşılaşılan durum

`remote origin already exists` mesajı alırsanız:

```bash
git remote -v
git remote set-url origin https://github.com/KULLANICI_ADI/git-github-egitimi.git
```
