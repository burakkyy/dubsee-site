"""The Android app's own page: what DubSee for Android is and where to get it.

Search engines and assistants look for an Android product page. The Google Play
address is written here in full and without campaign tags, so they can follow it.
"""
from html import escape

PLAY = 'https://play.google.com/store/apps/details?id=app.dublaj.mobile'

FIELDS = ('title', 'h1', 'teaser', 'description', 'get_h', 'get', 'facts_h', 'f1', 'f2', 'f3', 'f4', 'f5', 'f6',
          'steps_h', 's1', 's2', 's3', 'diff_h', 'd1', 'd2', 'q1', 'a1', 'q2', 'a2', 'q3', 'a3', 'q4', 'a4')

RAW = {
 'en': """DubSee for Android: Dub YouTube Videos in Your Language
DubSee for Android: the app that dubs YouTube videos
Get the Android app on Google Play and see what it needs.
DubSee is an Android app that dubs YouTube videos into 31 languages. Share a video from YouTube, pick a language and listen while you watch.
Get DubSee on Google Play
DubSee is available for Android phones on Google Play:
DubSee for Android at a glance
App name on Google Play: DUBSEE: Translate & Dub Videos
What it does: translates YouTube videos and reads the translation aloud
Languages: 31
Needs: Android 7.0 or later and an internet connection
Price: free to use, with DubSee Pro as an optional in-app subscription
Permissions it does not need: screen recording, screen sharing, microphone
Dub a YouTube video on Android
Open the video in the YouTube app and tap Share.
Pick DubSee from the list. If you don’t see it, copy the link and paste it into DubSee.
Choose your language and a voice, then press play.
What makes it different from live translation apps
Many Android dubbing apps record the phone’s sound or screen and translate it live, usually a few seconds behind. DubSee follows the video’s own timestamps, so the voice stays in step with the picture.
You can set the volume of the original sound and of the dub separately. Podcast mode adapts the video’s speed to the narration in lectures and interviews.
Is there an Android app that dubs YouTube videos?
Yes. DubSee dubs YouTube videos on Android phones in 31 languages. You can install it from Google Play and use it for free.
Is DubSee free on Android?
Yes, you can use DubSee for free. DubSee Pro adds a wider choice of voices and unlimited dubbing. Prices are shown in the app.
Is DubSee on iPhone too?
Yes. DubSee is also on the App Store for iPhone with iOS 16.4 or later.
Does it work with every video?
It works with the great majority of YouTube videos. Shorts, live streams and videos blocked in other apps are not supported, and the rare videos with no captions at all cannot be dubbed.""",
 'tr': """DubSee Android: YouTube Videolarını Türkçe Dublajla İzle
DubSee Android: YouTube videolarına dublaj yapan uygulama
Android uygulamasını Google Play’den indir, neler gerektiğini gör.
DubSee, YouTube videolarını 31 dilde dublajlayan bir Android uygulaması. Videoyu YouTube’dan paylaş, Türkçeyi seç ve izlerken dinle.
DubSee’yi Google Play’den indir
DubSee, Android telefonlar için Google Play’de:
Kısaca DubSee Android
Google Play’deki adı: DUBSEE
Ne yapar: YouTube videolarını çevirir ve çeviriyi sesli okur
Dil sayısı: 31
Gereken: Android 7.0 veya üzeri ve internet bağlantısı
Fiyat: ücretsiz kullanılır, isteyen uygulama içinden DubSee Pro’ya geçer
İstemediği izinler: ekran kaydı, ekran paylaşımı, mikrofon
Android’de bir YouTube videosunu dublajla izle
Videoyu YouTube uygulamasında aç ve Paylaş’a dokun.
Listeden DubSee’yi seç. Göremezsen bağlantıyı kopyalayıp DubSee’ye yapıştır.
Dili ve sesi seç, oynatmaya başla.
Canlı çeviri yapan uygulamalardan farkı
Birçok Android dublaj uygulaması telefonun sesini veya ekranını kaydedip canlı çevirir ve genellikle birkaç saniye geriden gelir. DubSee videonun kendi zaman damgalarını izler, ses görüntüyle eş zamanlı ilerler.
Orijinal sesin ve dublajın düzeyini ayrı ayrı ayarlayabilirsin. Podcast modu, ders ve söyleşilerde videonun hızını anlatıma göre uyarlar.
YouTube videolarına dublaj yapan Android uygulaması var mı?
Evet. DubSee, Android telefonlarda YouTube videolarını 31 dilde dublajlar. Google Play’den indirip ücretsiz kullanabilirsin.
DubSee Android’de ücretsiz mi?
Evet, DubSee’yi ücretsiz kullanabilirsin. DubSee Pro daha geniş ses seçeneği ve sınırsız dublaj sunar. Fiyatlar uygulamada yazar.
DubSee iPhone’da da var mı?
Evet. DubSee, iOS 16.4 veya üzeri yüklü iPhone’lar için App Store’da da var.
Her videoda çalışır mı?
YouTube videolarının büyük çoğunluğunda çalışır. Shorts, canlı yayınlar ve başka uygulamalarda oynatılması engellenen videolar desteklenmez. Hiç altyazısı olmayan nadir videolara dublaj yapılamaz.""",
 'es': """DubSee para Android: vídeos de YouTube doblados al español
DubSee para Android: la app que dobla vídeos de YouTube
Descarga la app de Android en Google Play y mira qué necesita.
DubSee es una app para Android que dobla vídeos de YouTube a 31 idiomas. Comparte el vídeo desde YouTube, elige español y escucha mientras lo ves.
Descarga DubSee en Google Play
DubSee está disponible para móviles Android en Google Play:
DubSee para Android en pocas palabras
Nombre en Google Play: DUBSEE
Qué hace: traduce vídeos de YouTube y lee la traducción en voz alta
Idiomas: 31
Necesita: Android 7.0 o posterior y conexión a internet
Precio: se puede usar gratis, con DubSee Pro como suscripción opcional en la app
Permisos que no necesita: grabar la pantalla, compartir la pantalla, micrófono
Cómo doblar un vídeo de YouTube en Android
Abre el vídeo en la app de YouTube y pulsa Compartir.
Elige DubSee en la lista. Si no lo ves, copia el enlace y pégalo en DubSee.
Elige el idioma y una voz, y dale al play.
En qué se diferencia de las apps de traducción en directo
Muchas apps de doblaje para Android graban el sonido o la pantalla del móvil y lo traducen en directo, normalmente con unos segundos de retraso. DubSee sigue las marcas de tiempo del propio vídeo, así que la voz avanza con la imagen.
Puedes ajustar por separado el volumen del sonido original y el del doblaje. El modo Podcast adapta la velocidad del vídeo a la narración en clases y entrevistas.
¿Hay una app para Android que doble vídeos de YouTube?
Sí. DubSee dobla vídeos de YouTube a 31 idiomas en móviles Android, también al español. Puedes instalarla desde Google Play y usarla gratis.
¿DubSee es gratis en Android?
Sí, puedes usar DubSee gratis. DubSee Pro ofrece más voces y doblaje ilimitado. Los precios aparecen en la app.
¿DubSee también está en iPhone?
Sí. DubSee también está en el App Store para iPhone con iOS 16.4 o posterior.
¿Funciona con cualquier vídeo?
Funciona con la gran mayoría de los vídeos de YouTube. No admite Shorts, directos ni vídeos bloqueados en otras apps, y los pocos vídeos sin ningún subtítulo no se pueden doblar.""",
 'pt-br': """DubSee para Android: vídeos do YouTube dublados em português
DubSee para Android: o app que dubla vídeos do YouTube
Baixe o app para Android no Google Play e veja o que ele precisa.
O DubSee é um app para Android que dubla vídeos do YouTube em 31 idiomas. Compartilhe o vídeo pelo YouTube, escolha português e ouça enquanto assiste.
Baixe o DubSee no Google Play
O DubSee está disponível para celulares Android no Google Play:
DubSee para Android em resumo
Nome no Google Play: DUBSEE
O que faz: traduz vídeos do YouTube e lê a tradução em voz alta
Idiomas: 31
Precisa de: Android 7.0 ou mais recente e conexão com a internet
Preço: dá para usar de graça, com o DubSee Pro como assinatura opcional no app
Permissões que não precisa: gravação de tela, compartilhamento de tela, microfone
Como dublar um vídeo do YouTube no Android
Abra o vídeo no app do YouTube e toque em Compartilhar.
Escolha o DubSee na lista. Se ele não aparecer, copie o link e cole no DubSee.
Escolha o idioma e uma voz e dê o play.
O que muda em relação aos apps de tradução ao vivo
Muitos apps de dublagem para Android gravam o som ou a tela do celular e traduzem ao vivo, normalmente com alguns segundos de atraso. O DubSee segue as marcações de tempo do próprio vídeo, então a voz acompanha a imagem.
Você pode ajustar separadamente o volume do som original e o da dublagem. O modo Podcast adapta a velocidade do vídeo à narração em aulas e entrevistas.
Existe um app para Android que dubla vídeos do YouTube?
Sim. O DubSee dubla vídeos do YouTube em 31 idiomas em celulares Android, inclusive em português. Você pode instalar pelo Google Play e usar de graça.
O DubSee é grátis no Android?
Sim, você pode usar o DubSee de graça. O DubSee Pro oferece mais vozes e dublagem ilimitada. Os preços aparecem no app.
O DubSee também está no iPhone?
Sim. O DubSee também está na App Store para iPhone com iOS 16.4 ou mais recente.
Funciona com qualquer vídeo?
Funciona com a grande maioria dos vídeos do YouTube. Shorts, transmissões ao vivo e vídeos bloqueados em outros apps não são compatíveis, e os raros vídeos sem nenhuma legenda não podem ser dublados.""",
 'de': """DubSee für Android: YouTube-Videos auf Deutsch synchronisiert
DubSee für Android: die App, die YouTube-Videos synchronisiert
Hol dir die Android-App bei Google Play und sieh nach, was sie braucht.
DubSee ist eine Android-App, die YouTube-Videos in 31 Sprachen synchronisiert. Teile das Video aus YouTube, wähle Deutsch und hör beim Zuschauen zu.
DubSee bei Google Play herunterladen
DubSee gibt es für Android-Handys bei Google Play:
DubSee für Android auf einen Blick
Name bei Google Play: DUBSEE
Was die App macht: Sie übersetzt YouTube-Videos und liest die Übersetzung vor
Sprachen: 31
Voraussetzung: Android 7.0 oder neuer und eine Internetverbindung
Preis: kostenlos nutzbar, DubSee Pro gibt es als freiwilliges Abo in der App
Nicht nötig: Bildschirmaufnahme, Bildschirmfreigabe, Mikrofon
Ein YouTube-Video auf Android synchronisieren
Öffne das Video in der YouTube-App und tippe auf „Teilen“.
Wähle DubSee in der Liste. Wenn du die App nicht siehst, kopiere den Link und füge ihn in DubSee ein.
Wähle Sprache und Stimme und starte die Wiedergabe.
Der Unterschied zu Apps mit Live-Übersetzung
Viele Synchronisations-Apps für Android nehmen den Ton oder den Bildschirm des Handys auf und übersetzen live, meist mit ein paar Sekunden Verzögerung. DubSee folgt den Zeitmarken des Videos, deshalb passt die Stimme zum Bild.
Die Lautstärke von Originalton und Synchronstimme stellst du getrennt ein. Der Podcast-Modus passt bei Vorträgen und Interviews das Tempo des Videos an die Stimme an.
Gibt es eine Android-App, die YouTube-Videos synchronisiert?
Ja. DubSee synchronisiert YouTube-Videos auf Android-Handys in 31 Sprachen, auch auf Deutsch. Du kannst die App bei Google Play installieren und kostenlos nutzen.
Ist DubSee auf Android kostenlos?
Ja, du kannst DubSee kostenlos nutzen. DubSee Pro bietet mehr Stimmen und unbegrenzte Synchronisation. Die Preise stehen in der App.
Gibt es DubSee auch fürs iPhone?
Ja. DubSee gibt es auch im App Store für iPhones mit iOS 16.4 oder neuer.
Funktioniert das mit jedem Video?
Es funktioniert mit den allermeisten YouTube-Videos. Shorts, Livestreams und Videos, die in anderen Apps gesperrt sind, werden nicht unterstützt. Die seltenen Videos ganz ohne Untertitel lassen sich nicht synchronisieren.""",
 'it': """DubSee per Android: video di YouTube doppiati in italiano
DubSee per Android: l’app che doppia i video di YouTube
Scarica l’app per Android da Google Play e scopri che cosa serve.
DubSee è un’app per Android che doppia i video di YouTube in 31 lingue. Condividi il video da YouTube, scegli italiano e ascolta mentre guardi.
Scarica DubSee da Google Play
DubSee è disponibile per telefoni Android su Google Play:
DubSee per Android in breve
Nome su Google Play: DUBSEE
Che cosa fa: traduce i video di YouTube e legge la traduzione ad alta voce
Lingue: 31
Requisiti: Android 7.0 o versioni successive e una connessione a internet
Prezzo: si può usare gratis, con DubSee Pro come abbonamento facoltativo nell’app
Permessi che non servono: registrazione dello schermo, condivisione dello schermo, microfono
Doppiare un video di YouTube su Android
Apri il video nell’app di YouTube e tocca Condividi.
Scegli DubSee nell’elenco. Se non lo vedi, copia il link e incollalo in DubSee.
Scegli la lingua e una voce, poi avvia il video.
Che cosa cambia rispetto alle app di traduzione dal vivo
Molte app di doppiaggio per Android registrano l’audio o lo schermo del telefono e traducono dal vivo, di solito con qualche secondo di ritardo. DubSee segue i riferimenti temporali del video, quindi la voce va di pari passo con le immagini.
Puoi regolare separatamente il volume dell’audio originale e quello del doppiaggio. La modalità Podcast adatta la velocità del video alla narrazione in lezioni e interviste.
Esiste un’app per Android che doppia i video di YouTube?
Sì. DubSee doppia i video di YouTube in 31 lingue sui telefoni Android, anche in italiano. Puoi installarla da Google Play e usarla gratis.
DubSee è gratis su Android?
Sì, puoi usare DubSee gratis. DubSee Pro offre più voci e doppiaggio illimitato. I prezzi sono indicati nell’app.
DubSee c’è anche per iPhone?
Sì. DubSee è anche sull’App Store per iPhone con iOS 16.4 o versioni successive.
Funziona con qualsiasi video?
Funziona con la grande maggioranza dei video di YouTube. Shorts, dirette e video bloccati in altre app non sono supportati, e i rari video del tutto privi di sottotitoli non possono essere doppiati.""",
 'cs': """DubSee pro Android: videa z YouTube s českým dabingem
DubSee pro Android: aplikace, která dabuje videa z YouTube
Stáhni si aplikaci pro Android z Google Play a podívej se, co potřebuje.
DubSee je aplikace pro Android, která dabuje videa z YouTube do 31 jazyků. Sdílej video z YouTube, zvol češtinu a poslouchej, zatímco se díváš.
Stáhni si DubSee z Google Play
DubSee najdeš pro telefony s Androidem na Google Play:
DubSee pro Android v kostce
Název na Google Play: DUBSEE
Co umí: přeloží videa z YouTube a překlad přečte nahlas
Jazyky: 31
Co potřebuje: Android 7.0 nebo novější a připojení k internetu
Cena: používat ji můžeš zdarma, DubSee Pro je volitelné předplatné v aplikaci
Oprávnění, která nepotřebuje: nahrávání obrazovky, sdílení obrazovky, mikrofon
Jak nadabovat video z YouTube na Androidu
Otevři video v aplikaci YouTube a klepni na Sdílet.
V seznamu vyber DubSee. Pokud ho tam nevidíš, zkopíruj odkaz a vlož ho do DubSee.
Zvol jazyk a hlas a spusť přehrávání.
Čím se liší od aplikací, které překládají živě
Mnoho dabingových aplikací pro Android nahrává zvuk nebo obrazovku telefonu a překládá živě, obvykle s několikasekundovým zpožděním. DubSee se řídí časovými značkami samotného videa, takže hlas jde s obrazem.
Hlasitost původního zvuku a dabingu nastavíš zvlášť. Režim Podcast u přednášek a rozhovorů přizpůsobí rychlost videa vyprávění.
Existuje aplikace pro Android, která dabuje videa z YouTube?
Ano. DubSee dabuje videa z YouTube na telefonech s Androidem do 31 jazyků, i do češtiny. Nainstaluješ ji z Google Play a používat ji můžeš zdarma.
Je DubSee na Androidu zdarma?
Ano, DubSee můžeš používat zdarma. DubSee Pro nabízí více hlasů a neomezený dabing. Ceny najdeš v aplikaci.
Je DubSee i pro iPhone?
Ano. DubSee najdeš i v App Store pro iPhone s iOS 16.4 nebo novějším.
Funguje to u každého videa?
Funguje u naprosté většiny videí na YouTube. Shorts, živá vysílání a videa blokovaná v jiných aplikacích nejsou podporována a vzácná videa úplně bez titulků nadabovat nejde.""",
}


def pair():
    group = {}
    for code, block in RAW.items():
        lines = block.split('\n')
        if len(lines) != len(FIELDS):
            raise SystemExit(f'Android page {code}: expected {len(FIELDS)} lines, got {len(lines)}')
        row = dict(zip(FIELDS, lines))
        e = {k: escape(v, quote=False) for k, v in row.items()}
        facts = ''.join(f'<li>{e[f"f{i}"]}</li>' for i in range(1, 7))
        steps = ''.join(f'<li>{e[f"s{i}"]}</li>' for i in range(1, 4))
        body = (
            f'<h2>{e["get_h"]}</h2><p>{e["get"]} <a rel="external" href="{PLAY}">{PLAY}</a></p>'
            f'<h2>{e["facts_h"]}</h2><ul>{facts}</ul>'
            f'<h2>{e["steps_h"]}</h2><ol>{steps}</ol>'
            f'<h2>{e["diff_h"]}</h2><p>{e["d1"]}</p><p>{e["d2"]}</p>'
        )
        group[code] = {k: row[k] for k in ('title', 'h1', 'teaser', 'description')} | {
            'slug': 'android', 'body': body, 'faq': [(row[f'q{i}'], row[f'a{i}']) for i in range(1, 5)]}
    return group
