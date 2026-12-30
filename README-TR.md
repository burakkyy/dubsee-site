# DubSee mobil web sitesi

[DubSee](https://dubsee.app/) Android ve iPhone için YouTube video çevirisi ve dublajını 31 dilde tanıtır. Rehberler cihazlarda bağlantı paylaşmayı ve ses ayarlarını anlatır.

## Üretim

GitHub Pages bu deponun main dalındaki kök klasörü sunar. Python 3.10 veya üzeriyle depo kökünde çalıştırın.

```sh
python scripts/build.py
python scripts/check.py
python scripts/check_seo.py
python scripts/check_language_routing.py
node scripts/check_language_routing.cjs
```

Üretilen HTML, XML ve metin dosyalarını kaynaklarıyla birlikte kaydedin. Önizleme için `python -m http.server 8080 --bind 127.0.0.1` komutunu çalıştırın. GitHub Pages yayını tamamlanınca `python scripts/check_seo.py --live` ile canlı adresleri doğrulayın.

## İçerik ve bağlantılar

- `config.json` içinde site adresi, Google doğrulama etiketi, destek adresi ve iki mağaza bağlantısı bulunur. Giriş sayfaları ve rehberler aynı uygulama kimliğini ve mağaza bağlantılarını kullanır.
- `scripts/positioning.py` ürün özelliklerini, `scripts/search_copy.py` başlıkları, açıklamaları ve SSS yanıtlarını içerir. Diğer yerelleştirilmiş etiketler `scripts/locales.py` ve `scripts/taglines.py` dosyalarındadır.
- `scripts/strengths.py` gizlilik, eş zamanlı ses ve bütçe mesajlarını 32 dilde içerir ve diğer metinlerin üzerine yazılır. Altyazı şartı yalnızca “her videoda çalışır mı?” sorusunda geçer.
- `scripts/compare.py` rakip karşılaştırma sayfasıdır. Tabloyu değiştirirken kaynak sayfaları yeniden oku ve `CHECKED` tarihini güncelle. `scripts/android_guides.py` Android rehberinin diğer dillerini içerir. `scripts/compare_more.py` karşılaştırmanın YouTube otomatik dublajında olmayan 9 dilini, `scripts/voice_translation.py` "YouTube videosunu sesli çevir" sayfalarını içerir.
- `scripts/guides.py` rehberleri çiftler halinde tanımlar. Mevcut bağlantıları koruyun. Her yeni çift otomatik olarak rehber bağlantılarına ve site haritasına eklenir.
- `content/*.source` gizlilik, kullanım şartları ve destek içeriklerinin İngilizce ve Türkçe kaynaklarıdır. Diğer dillerde İngilizce içeriğin asıl adresi kullanılır. Tekil hesap silme sayfası `delete-account.html` dosyasıdır.
- `assets/site.css` ve `assets/mobile-refinement.css` yerleşimi, `assets/site.js` dil önerisini ve etkileşimleri yönetir. Ana metin, bağlantılar ve SSS JavaScript kapalıyken de okunur.

Site https://dubsee.app adresinde yayınlanır. burakkyy.github.io deposu yalnızca eski kök adres içindir. [Google ayarları](GOOGLE-SETUP-TR.md) ve [kontroller](QA-TR.md) ek ayrıntıları içerir.
