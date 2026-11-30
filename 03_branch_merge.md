# 03 — Branch, merge ve conflict

## Branch oluşturma

Branch, ana geliştirme çizgisini bozmadan yeni bir özellik üzerinde çalışmayı sağlar.

```bash
git switch -c yeni-ozellik
# Dosyalarda değişiklik yapın
git add .
git commit -m "Yeni özelliği ekle"
git branch
git switch main
git merge yeni-ozellik
```

Eski Git sürümlerinde dal değiştirmek için `git checkout` komutu da kullanılabilir.

## Merge conflict nasıl oluşur?

İki dal aynı dosyanın aynı satırını farklı şekilde değiştirdiğinde Git otomatik birleştirme yapamayabilir. Bu bir hata değil, çözülmesi gereken bir durumdur.

1. `git status` ile çatışan dosyaları bulun.
2. Dosyayı açın; `<<<<<<<`, `=======`, `>>>>>>>` işaretleri arasından korunacak içeriği seçin.
3. İşaretleri silip dosyayı kaydedin.
4. `git add DOSYA_ADI` çalıştırın.
5. `git commit` ile birleştirmeyi tamamlayın.

## Güvenli iptal

Bir merge sırasında çözümden vazgeçmek isterseniz:

```bash
git merge --abort
```

Bu komutu yalnızca devam eden bir merge işlemini iptal etmek istediğinizde kullanın.
