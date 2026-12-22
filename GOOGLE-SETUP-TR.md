# Google ve ChatGPT arama ayarları

## Site haritası

[Kök site haritası](https://burakkyy.github.io/sitemap.xml) proje sayfalarını ve kök ana sayfayı doğrudan listeler. Proje derlendikten sonra `python scripts/host_sitemap.py ../burakkyy.github.io` komutuyla kök depo kopyasını güncelleyin. Son parametre kök deponun yerel yoludur. İki depodaki değişiklikleri birlikte yayımlayın.

- [Proje site haritası](https://burakkyy.github.io/dubsee-site/sitemap.xml) 31 dilde 32 ana sayfa (Portekiz ve Brezilya ayrı), 16 rehber, 6 destek ve hukuk sayfası ile 1 hesap silme sayfasını kapsar.
- [Kök ana sayfa haritası](https://burakkyy.github.io/sitemap-home.xml) yalnızca alan adı kökünü listeler.

Proje üreticisi eski sitemap-pages.xml, sitemap-generated.xml, sitemap-index.xml ve sitemap.txt adreslerini aynı URL listesiyle uyumlu tutar. Yeni gönderimlerde ana haritayı kullanın. Son değişiklik tarihi, HTML aynı kaldığında korunur. Apple oturum açma dönüş adresi noindex olarak kalır.

## Tarayıcılar

[Etkin robots.txt](https://burakkyy.github.io/robots.txt) ayrı kök depodadır. OAI-SearchBot, Googlebot ve Bingbot erişimi açıktır. GPTBot için mevcut eğitim taraması tercihi korunur. Projedeki robots.txt, alan adı kökündeki dosyanın yerine geçmez. [OpenAI tarayıcıları](https://developers.openai.com/api/docs/bots) arama ve eğitim seçeneklerini ayrı açıklar.

## Doğrulama ve takip

Search Console’da hem kök hem de /dubsee-site/ mülkü bulunur. Kök doğrulama dosyasını ve config.json içindeki doğrulama etiketini koruyun. Site Haritaları raporunda gönderim tarihinden ayrı olarak son okuma tarihini, durumunu ve keşfedilen adresleri izleyin. Canlı URL testi bir adresin erişilebilirliğini ölçer. Başarılı bir gönderim tek başına okuma veya dizine ekleme anlamına gelmez.

Google’ın [site haritası rehberi](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) ve [rapor açıklaması](https://support.google.com/webmasters/answer/7451001?hl=tr) hata inceleme adımlarını içerir.
