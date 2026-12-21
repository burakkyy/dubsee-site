# Yayın kontrolleri

- `python scripts/check.py` tüm HTML sayfalarında yerel bağlantıları, Android ve iPhone mağaza adreslerini, yapılandırılmış veriyi, SSS metinlerini ve XML ile metin haritalarının eşleşmesini denetler. Gizlilik ve kullanım şartı metinlerini verilen kaynaklarla karşılaştırır.
- `python scripts/check_seo.py` başlıkları, açıklamaları, canonical ve hreflang bağlantılarını doğrular. `--live` seçeneği ile alan adı kökünü, haritaları, listelenen sayfaları, robots.txt ve app-ads.txt erişimini de denetler.
- `python scripts/check_language_routing.py` ve `node scripts/check_language_routing.cjs` sayfaların zorunlu dil yönlendirmesi yapmadığını denetler.
- Mobil görünümde Türkçe, İngilizce, uzun metinli bir dil ve sağdan sola yazılan Arapça ile başlığı, iki mağaza seçeneğini ve dil menüsünü kontrol edin. Türkçe ve İngilizce Android ve iPhone rehberlerinde diğer dile geçiş aynı rehberi açmalıdır.

Bu testler Google dizin kapsamı, ChatGPT görünürlüğü veya sıralama ölçümü yapmaz.
