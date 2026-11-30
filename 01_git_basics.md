# 01 — Git temelleri

## Git ne işe yarar?
Git, dosyalardaki değişiklikleri zaman içinde kaydeden dağıtık bir sürüm kontrol sistemidir. Önceki sürümlere dönmeyi, değişiklikleri karşılaştırmayı ve ekipçe çalışmayı kolaylaştırır. Git yerel bilgisayarınızda çalışır; GitHub ise Git depolarını çevrimiçi barındıran bir platformdur.

## İlk depo

```bash
mkdir git-pratik
cd git-pratik
git init
git status
```

`git init` klasörü Git deposuna dönüştürür. `git status`, hangi dosyaların yeni veya değiştirilmiş olduğunu gösterir.

## İlk commit

```bash
echo "Merhaba Git" > notlar.txt
git status
git add notlar.txt
git status
git commit -m "İlk not dosyasını ekle"
git log --oneline
```

- **Working directory:** Üzerinde çalıştığınız dosyalar.
- **Staging area:** Bir sonraki commit'e dahil edilmek üzere seçilen değişiklikler.
- **Commit:** Seçilen değişikliklerin açıklamalı kaydı.

## Değişiklikleri inceleme

```bash
echo "İkinci satır" >> notlar.txt
git diff
git add notlar.txt
git diff --staged
git commit -m "Notlara ikinci satırı ekle"
git log --oneline
```

## Kimlik ayarı

```bash
git config --global user.name "Ad Soyad"
git config --global user.email "github e-posta adresiniz"
git config --global --list
```

E-posta adresi olarak GitHub hesabınızda kullanmayı tercih ettiğiniz adresi girin. İsterseniz GitHub'ın gizlilik e-posta adresini kullanabilirsiniz.

## Anlatım soruları

1. `git add` ile `git commit` arasındaki fark nedir?
2. `git status` hangi bilgileri verir?
3. Commit mesajı neden açıklayıcı olmalıdır?
