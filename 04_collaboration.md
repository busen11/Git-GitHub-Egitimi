# 04 — GitHub ile ekip çalışması

## Pull Request (PR)

Pull Request, bir daldaki değişikliklerin başka bir dala alınmasını inceleme ve tartışma sürecidir.

1. Yeni bir branch oluşturun.
2. Değişiklik yapıp commit edin.
3. `git push -u origin branch-adi` ile GitHub'a gönderin.
4. GitHub'da **Compare & pull request** seçin.
5. Açıklama yazın, değişiklikleri inceleyin ve PR oluşturun.
6. İnceleme sonrası uygun olduğunda merge edin.

## Issue

Issue; hata bildirimi, yeni özellik isteği veya yapılacak işin takibi için kullanılır. İyi bir issue şunları içerir:

- Açık ve kısa başlık
- Sorunun veya isteğin açıklaması
- Tekrarlama adımları (hata ise)
- Beklenen ve gerçekleşen sonuç
- Varsa ekran görüntüsü veya hata çıktısı

## Örnek ekip akışı

`Issue aç → branch oluştur → kodla → commit → push → Pull Request → inceleme → merge`

## Anlatım soruları

1. Pull Request ile commit aynı şey midir?
2. Issue hangi durumlarda kullanılır?
3. Neden doğrudan `main` dalında çalışmak yerine branch açarız?
