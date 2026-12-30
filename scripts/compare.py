"""Comparison of phone apps that dub YouTube videos.

Every claim about another app comes from that app's own page. When you edit the
table, re-read the sources and change CHECKED.
"""
from html import escape
from strengths import STRENGTHS
import compare_more

CHECKED = {'en': '26 December 2026', 'tr': '26 Aralık 2026', 'es': '26 de diciembre de 2026',
           'pt-br': '26 de dezembro de 2026', 'de': '26. Dezember 2026', 'it': '26 dicembre 2026',
           'cs': '26. prosinci 2026'}
SOURCES = {
    'DubMog': 'https://get.dubmog.com/pt/traduzir-video-para-portugues.html',
    'myDubber': 'https://apps.apple.com/de/app/id6835244251',
    'FyDub': 'https://apps.apple.com/de/app/id1503280726',
    'ListenDub': 'https://play.google.com/store/apps/details?id=com.listendub.android',
}
APPS = ('DubSee', 'DubMog', 'myDubber', 'FyDub', 'ListenDub')

ROWS = {
 'en': [
  ('Phones', 'Android 7.0+ and iPhone (iOS 16.4+)', 'Android 10+ and iPhone (iOS 18+) for dubbing other apps', 'iPhone only, iOS 27+', 'iPhone, iOS 13+', 'Android'),
  ('How it hears the video', 'Follows the video’s own timestamps. No screen recording, no microphone', 'Listens to the sound another app is playing', 'Uses the sound of a broadcast you start on the phone', 'Reads the video’s text and syncs a voice', 'Reads the video’s text and speaks it sentence by sentence'),
  ('Where the voice sits', 'Timed to the picture', 'About 3.3 seconds after the speaker (median, Pro Live)', 'Video waits a few seconds for the dub; live streams about 15 seconds behind', 'Timed to the picture', 'Timed to the picture'),
  ('Free use', 'Yes', 'Yes, standard mode', 'Free trial period, then minutes', 'No, one-time price', 'Yes'),
  ('Paid plan', 'Pro: 10 voices, unlimited dubbing', 'Pro: US$9.99 a month with 600 minutes', 'Minutes are used up while dubbing', '€22.99 once (German store)', 'Optional membership'),
  ('Live streams', 'No', 'Yes', 'Yes', 'Not stated', 'Not stated'),
 ],
 'tr': [
  ('Telefon', 'Android 7.0+ ve iPhone (iOS 16.4+)', 'Diğer uygulamaları dublajlamak için Android 10+ ve iPhone (iOS 18+)', 'Yalnızca iPhone, iOS 27+', 'iPhone, iOS 13+', 'Android'),
  ('Videoyu nasıl takip eder?', 'Videonun kendi zaman damgalarını izler. Ekran kaydı ve mikrofon yok', 'Başka uygulamada çalan sesi dinler', 'Telefonda başlattığın yayının sesini kullanır', 'Videonun metnini okur ve sesi eşler', 'Videonun metnini okur, cümle cümle seslendirir'),
  ('Ses ne zaman gelir?', 'Görüntüyle eş zamanlı', 'Konuşmacıdan yaklaşık 3,3 saniye sonra (ortanca, Pro Live)', 'Video dublaj için birkaç saniye bekler, canlı yayında yaklaşık 15 saniye geriden gelir', 'Görüntüyle eş zamanlı', 'Görüntüyle eş zamanlı'),
  ('Ücretsiz kullanım', 'Var', 'Var, standart mod', 'Deneme süresi, sonra dakika', 'Yok, tek seferlik ücret', 'Var'),
  ('Ücretli plan', 'Pro: 10 seslendirici, sınırsız dublaj', 'Pro: ayda 9,99 dolar, 600 dakika', 'Dublaj yaptıkça dakika harcanır', 'Tek sefer 22,99 € (Almanya mağazası)', 'İsteğe bağlı üyelik'),
  ('Canlı yayın', 'Yok', 'Var', 'Var', 'Belirtilmemiş', 'Belirtilmemiş'),
 ],
 'es': [
  ('Móviles', 'Android 7.0+ y iPhone (iOS 16.4+)', 'Android 10+ y iPhone (iOS 18+) para doblar otras apps', 'Solo iPhone, iOS 27+', 'iPhone, iOS 13+', 'Android'),
  ('Cómo sigue el vídeo', 'Sigue las marcas de tiempo del propio vídeo. Sin grabar la pantalla ni usar el micrófono', 'Escucha el sonido que reproduce otra app', 'Usa el sonido de una emisión que inicias en el móvil', 'Lee el texto del vídeo y sincroniza una voz', 'Lee el texto del vídeo y lo dice frase a frase'),
  ('Cuándo suena la voz', 'Al ritmo de la imagen', 'Unos 3,3 segundos después de quien habla (mediana, Pro Live)', 'El vídeo espera unos segundos al doblaje; los directos van unos 15 segundos por detrás', 'Al ritmo de la imagen', 'Al ritmo de la imagen'),
  ('Uso gratuito', 'Sí', 'Sí, modo estándar', 'Periodo de prueba y después minutos', 'No, pago único', 'Sí'),
  ('Plan de pago', 'Pro: 10 voces y doblaje ilimitado', 'Pro: 9,99 USD al mes con 600 minutos', 'Los minutos se gastan al doblar', '22,99 € una vez (tienda alemana)', 'Suscripción opcional'),
  ('Directos', 'No', 'Sí', 'Sí', 'No lo indica', 'No lo indica'),
 ],
 'pt-br': [
  ('Celulares', 'Android 7.0+ e iPhone (iOS 16.4+)', 'Android 10+ e iPhone (iOS 18+) para dublar outros apps', 'Só iPhone, iOS 27+', 'iPhone, iOS 13+', 'Android'),
  ('Como acompanha o vídeo', 'Segue as marcações de tempo do próprio vídeo. Sem gravar a tela nem usar o microfone', 'Escuta o som que outro app está tocando', 'Usa o som de uma transmissão que você inicia no celular', 'Lê o texto do vídeo e sincroniza uma voz', 'Lê o texto do vídeo e fala frase por frase'),
  ('Quando a voz aparece', 'No tempo da imagem', 'Cerca de 3,3 segundos depois de quem fala (mediana, Pro Live)', 'O vídeo espera alguns segundos pela dublagem; as lives ficam cerca de 15 segundos atrás', 'No tempo da imagem', 'No tempo da imagem'),
  ('Uso gratuito', 'Sim', 'Sim, modo padrão', 'Período de teste e depois minutos', 'Não, pagamento único', 'Sim'),
  ('Plano pago', 'Pro: 10 vozes e dublagem ilimitada', 'Pro: US$ 9,99 por mês com 600 minutos', 'Os minutos são gastos durante a dublagem', '€ 22,99 uma única vez (loja alemã)', 'Assinatura opcional'),
  ('Transmissões ao vivo', 'Não', 'Sim', 'Sim', 'Não informado', 'Não informado'),
 ],
 'de': [
  ('Handys', 'Android 7.0+ und iPhone (iOS 16.4+)', 'Android 10+ und iPhone (iOS 18+), um andere Apps zu synchronisieren', 'Nur iPhone, iOS 27+', 'iPhone, iOS 13+', 'Android'),
  ('Wie die App dem Video folgt', 'Folgt den Zeitmarken des Videos. Keine Bildschirmaufnahme, kein Mikrofon', 'Hört den Ton, den eine andere App abspielt', 'Nutzt den Ton einer Übertragung, die du auf dem Handy startest', 'Liest den Text des Videos und passt eine Stimme an', 'Liest den Text des Videos Satz für Satz vor'),
  ('Wann die Stimme kommt', 'Passend zum Bild', 'Rund 3,3 Sekunden nach dem Sprecher (Median, Pro Live)', 'Das Video wartet einige Sekunden auf die Synchronisation, Livestreams liegen etwa 15 Sekunden zurück', 'Passend zum Bild', 'Passend zum Bild'),
  ('Kostenlos nutzbar', 'Ja', 'Ja, Standardmodus', 'Testzeitraum, danach Minuten', 'Nein, Einmalpreis', 'Ja'),
  ('Bezahlversion', 'Pro: 10 Stimmen, unbegrenzt synchronisieren', 'Pro: 9,99 US-Dollar im Monat mit 600 Minuten', 'Minuten werden beim Synchronisieren verbraucht', 'Einmalig 22,99 € (deutscher Store)', 'Optionale Mitgliedschaft'),
  ('Livestreams', 'Nein', 'Ja', 'Ja', 'Keine Angabe', 'Keine Angabe'),
 ],
 'it': [
  ('Telefoni', 'Android 7.0+ e iPhone (iOS 16.4+)', 'Android 10+ e iPhone (iOS 18+) per doppiare altre app', 'Solo iPhone, iOS 27+', 'iPhone, iOS 13+', 'Android'),
  ('Come segue il video', 'Segue i riferimenti temporali del video. Nessuna registrazione dello schermo, nessun microfono', 'Ascolta l’audio riprodotto da un’altra app', 'Usa l’audio di una trasmissione che avvii sul telefono', 'Legge il testo del video e sincronizza una voce', 'Legge il testo del video e lo pronuncia frase per frase'),
  ('Quando arriva la voce', 'A tempo con le immagini', 'Circa 3,3 secondi dopo chi parla (mediana, Pro Live)', 'Il video attende qualche secondo il doppiaggio; le dirette sono indietro di circa 15 secondi', 'A tempo con le immagini', 'A tempo con le immagini'),
  ('Uso gratuito', 'Sì', 'Sì, modalità standard', 'Periodo di prova, poi minuti', 'No, prezzo una tantum', 'Sì'),
  ('Piano a pagamento', 'Pro: 10 voci e doppiaggio illimitato', 'Pro: 9,99 USD al mese con 600 minuti', 'I minuti si consumano durante il doppiaggio', '22,99 € una tantum (store tedesco)', 'Abbonamento facoltativo'),
  ('Dirette', 'No', 'Sì', 'Sì', 'Non indicato', 'Non indicato'),
 ],
 'cs': [
  ('Telefony', 'Android 7.0+ a iPhone (iOS 16.4+)', 'Android 10+ a iPhone (iOS 18+) pro dabing jiných aplikací', 'Jen iPhone, iOS 27+', 'iPhone, iOS 13+', 'Android'),
  ('Jak aplikace sleduje video', 'Řídí se časovými značkami videa. Bez nahrávání obrazovky a bez mikrofonu', 'Poslouchá zvuk, který přehrává jiná aplikace', 'Používá zvuk vysílání, které spustíš v telefonu', 'Čte text videa a sladí s ním hlas', 'Čte text videa větu po větě'),
  ('Kdy zazní hlas', 'Současně s obrazem', 'Asi 3,3 sekundy po mluvčím (medián, Pro Live)', 'Video čeká na dabing několik sekund, živá vysílání jsou asi 15 sekund pozadu', 'Současně s obrazem', 'Současně s obrazem'),
  ('Použití zdarma', 'Ano', 'Ano, standardní režim', 'Zkušební doba, potom minuty', 'Ne, jednorázová cena', 'Ano'),
  ('Placená verze', 'Pro: 10 hlasů a neomezený dabing', 'Pro: 9,99 USD měsíčně s 600 minutami', 'Minuty se při dabingu odečítají', 'Jednorázově 22,99 € (německý obchod)', 'Volitelné členství'),
  ('Živá vysílání', 'Ne', 'Ano', 'Ano', 'Neuvedeno', 'Neuvedeno'),
 ],
}

TEXT = {
 'en': {
  'slug': 'compare',
  'title': 'YouTube Dubbing Apps for Android and iPhone Compared | DubSee',
  'h1': 'Which YouTube dubbing app should you choose?',
  'teaser': 'Compare DubSee with DubMog, myDubber, FyDub and ListenDub.',
  'description': 'DubSee, DubMog, myDubber, FyDub and ListenDub side by side: supported phones, privacy, voice timing, free use and price.',
  'short_h': 'The short answer',
  'short': [
   '<strong>Choose DubSee</strong> if you want to watch YouTube videos in your language with the voice in step with the picture, without sharing your screen. It works on Android and iPhone, including older phones, and you can start for free.',
   '<strong>Choose DubMog or myDubber</strong> if you need live streams. Both say they support them, and DubSee doesn’t.',
   '<strong>Look at FyDub or ListenDub</strong> if you use only one kind of phone and want a one-time price on iPhone or an optional membership on Android.',
  ],
  'table_h': 'The apps side by side',
  'feature': 'Feature',
  'why_note': 'What makes DubSee different',
  'not_h': 'What DubSee doesn’t do',
  'not': 'DubSee is made for regular YouTube videos. It doesn’t support Shorts or live streams, and it doesn’t export a dubbed video file. See <a href="../#faq">which videos work</a>.',
  'src_h': 'How we made this comparison',
  'src': 'This page is written by the DubSee team. We took the details about the other apps from their own store or product pages on {date} and haven’t tested the apps ourselves. Prices and features can change, so check the linked page before you buy.',
  'faq': [
   ('Which YouTube dubbing apps don’t record the screen?', 'DubSee doesn’t record your screen or ask for microphone access. FyDub and ListenDub also describe working from the video itself. DubMog and myDubber work from the sound playing on the phone.'),
   ('Why is a live-translated voice late?', 'An app that listens to the audio has to hear a sentence before it can translate and say it. DubMog, for example, gives a median of 3.3 seconds for its Pro Live mode. DubSee follows the video’s timestamps, so the voice is timed to the picture.'),
   ('Which app works on both Android and iPhone?', 'Of the apps on this page, DubSee and DubMog list both. DubSee runs on Android 7.0 or later and iOS 16.4 or later.'),
  ],
 },
 'tr': {
  'slug': 'karsilastirma',
  'title': 'YouTube Dublaj Uygulamaları Karşılaştırması | DubSee',
  'h1': 'Hangi YouTube dublaj uygulamasını seçmelisin?',
  'teaser': 'DubSee’yi DubMog, myDubber, FyDub ve ListenDub ile karşılaştır.',
  'description': 'DubSee, DubMog, myDubber, FyDub ve ListenDub yan yana: desteklenen telefonlar, gizlilik, sesin zamanlaması, ücretsiz kullanım ve fiyat.',
  'short_h': 'Kısa cevap',
  'short': [
   'YouTube videolarını ekranını paylaşmadan, görüntüyle eş zamanlı bir sesle kendi dilinde izlemek istiyorsan <strong>DubSee’yi seç</strong>. Eski telefonlar dahil Android ve iPhone’da çalışır, ücretsiz başlayabilirsin.',
   'Canlı yayın izleyeceksen <strong>DubMog veya myDubber’a bak</strong>. İkisi de canlı yayını desteklediğini belirtiyor, DubSee desteklemiyor.',
   'Tek tür telefon kullanıyor ve iPhone’da tek seferlik ücret ya da Android’de isteğe bağlı üyelik arıyorsan <strong>FyDub veya ListenDub’a bak</strong>.',
  ],
  'table_h': 'Uygulamalar yan yana',
  'feature': 'Özellik',
  'why_note': 'DubSee’yi farklı yapan ne?',
  'not_h': 'DubSee ne yapmaz?',
  'not': 'DubSee standart YouTube videoları için hazırlandı. Shorts ve canlı yayınları desteklemez, dublajlı video dosyası oluşturmaz. <a href="../#faq">Hangi videolarda çalıştığına bak</a>.',
  'src_h': 'Bu karşılaştırmayı nasıl hazırladık?',
  'src': 'Bu sayfayı DubSee ekibi hazırladı. Diğer uygulamaların bilgilerini {date} tarihinde kendi mağaza veya ürün sayfalarından aldık, uygulamaları kendimiz denemedik. Fiyatlar ve özellikler değişebilir, satın almadan önce bağlantıdaki sayfayı kontrol et.',
  'faq': [
   ('Hangi YouTube dublaj uygulamaları ekranı kaydetmez?', 'DubSee ekranını kaydetmez ve mikrofon izni istemez. FyDub ve ListenDub da doğrudan videodan çalıştığını anlatıyor. DubMog ve myDubber telefonda çalan sesten yararlanır.'),
   ('Canlı çevrilen ses neden geç gelir?', 'Sesi dinleyen bir uygulama, cümleyi çevirip söylemeden önce duymak zorundadır. Örneğin DubMog, Pro Live modu için ortanca 3,3 saniye gecikme bildiriyor. DubSee videonun zaman damgalarını izler, bu yüzden ses görüntüye göre zamanlanır.'),
   ('Hem Android’de hem iPhone’da çalışan uygulama hangisi?', 'Bu sayfadaki uygulamalardan DubSee ve DubMog iki telefon türünü de listeliyor. DubSee, Android 7.0 ve üzeri ile iOS 16.4 ve üzerinde çalışır.'),
  ],
 },
 'es': {
  'slug': 'comparar-apps-doblaje-youtube',
  'title': 'Apps para doblar vídeos de YouTube: comparativa | DubSee',
  'h1': '¿Qué app elegir para doblar vídeos de YouTube al español?',
  'teaser': 'Compara DubSee con DubMog, myDubber, FyDub y ListenDub.',
  'description': 'DubSee, DubMog, myDubber, FyDub y ListenDub frente a frente: móviles compatibles, privacidad, ritmo de la voz, uso gratuito y precio.',
  'short_h': 'La respuesta corta',
  'short': [
   '<strong>Elige DubSee</strong> si quieres ver vídeos de YouTube en español con la voz al ritmo de la imagen y sin compartir tu pantalla. Funciona en Android y iPhone, también en móviles con unos años, y puedes empezar gratis.',
   '<strong>Elige DubMog o myDubber</strong> si necesitas ver directos. Las dos dicen admitirlos y DubSee no.',
   '<strong>Mira FyDub o ListenDub</strong> si usas un solo tipo de móvil y prefieres un pago único en iPhone o una suscripción opcional en Android.',
  ],
  'table_h': 'Las apps, una al lado de otra',
  'feature': 'Característica',
  'why_note': 'Qué hace diferente a DubSee',
  'not_h': 'Lo que DubSee no hace',
  'not': 'DubSee está pensada para los vídeos normales de YouTube. No admite Shorts ni directos y no exporta un archivo de vídeo doblado. Consulta <a href="../#faq">con qué vídeos funciona</a>.',
  'src_h': 'Cómo hemos hecho esta comparativa',
  'src': 'Esta página la escribe el equipo de DubSee. Tomamos los datos de las demás apps de sus propias páginas de tienda o de producto el {date} y no las hemos probado. Los precios y las funciones pueden cambiar, así que revisa la página enlazada antes de comprar.',
  'faq': [
   ('¿Qué apps de doblaje de YouTube no graban la pantalla?', 'DubSee no graba la pantalla ni pide acceso al micrófono. FyDub y ListenDub también explican que trabajan a partir del propio vídeo. DubMog y myDubber usan el sonido que se reproduce en el móvil.'),
   ('¿Por qué llega tarde la voz traducida en directo?', 'Una app que escucha el audio tiene que oír la frase antes de traducirla y decirla. DubMog, por ejemplo, indica una mediana de 3,3 segundos en su modo Pro Live. DubSee sigue las marcas de tiempo del vídeo, así que la voz va al ritmo de la imagen.'),
   ('¿Qué app funciona en Android y en iPhone?', 'De las apps de esta página, DubSee y DubMog indican los dos sistemas. DubSee funciona con Android 7.0 o posterior y con iOS 16.4 o posterior.'),
  ],
 },
 'pt-br': {
  'slug': 'comparar-apps-dublagem-youtube',
  'title': 'Apps para dublar vídeos do YouTube: comparação | DubSee',
  'h1': 'Qual app escolher para dublar vídeos do YouTube em português?',
  'teaser': 'Compare o DubSee com DubMog, myDubber, FyDub e ListenDub.',
  'description': 'DubSee, DubMog, myDubber, FyDub e ListenDub lado a lado: celulares compatíveis, privacidade, tempo da voz, uso gratuito e preço.',
  'short_h': 'A resposta curta',
  'short': [
   '<strong>Escolha o DubSee</strong> se você quer assistir a vídeos do YouTube em português com a voz no tempo da imagem e sem compartilhar a tela. Ele funciona no Android e no iPhone, inclusive em celulares mais antigos, e dá para começar de graça.',
   '<strong>Escolha o DubMog ou o myDubber</strong> se você precisa ver lives. Os dois informam que são compatíveis, e o DubSee não é.',
   '<strong>Veja o FyDub ou o ListenDub</strong> se você usa um só tipo de celular e prefere pagamento único no iPhone ou assinatura opcional no Android.',
  ],
  'table_h': 'Os apps lado a lado',
  'feature': 'Recurso',
  'why_note': 'O que o DubSee tem de diferente',
  'not_h': 'O que o DubSee não faz',
  'not': 'O DubSee foi feito para vídeos comuns do YouTube. Ele não é compatível com Shorts nem lives e não exporta um arquivo de vídeo dublado. Veja <a href="../#faq">com quais vídeos funciona</a>.',
  'src_h': 'Como fizemos esta comparação',
  'src': 'Esta página foi escrita pela equipe do DubSee. Pegamos as informações dos outros apps nas páginas de loja ou de produto de cada um em {date} e não testamos esses apps. Preços e recursos podem mudar, então confira a página do link antes de comprar.',
  'faq': [
   ('Quais apps de dublagem do YouTube não gravam a tela?', 'O DubSee não grava a tela nem pede acesso ao microfone. O FyDub e o ListenDub também descrevem que trabalham a partir do próprio vídeo. O DubMog e o myDubber usam o som que está tocando no celular.'),
   ('Por que a voz traduzida ao vivo chega atrasada?', 'Um app que escuta o áudio precisa ouvir a frase antes de traduzir e falar. O DubMog, por exemplo, informa uma mediana de 3,3 segundos no modo Pro Live. O DubSee segue as marcações de tempo do vídeo, por isso a voz fica no tempo da imagem.'),
   ('Qual app funciona no Android e no iPhone?', 'Dos apps desta página, o DubSee e o DubMog listam os dois sistemas. O DubSee funciona no Android 7.0 ou mais recente e no iOS 16.4 ou mais recente.'),
  ],
 },
 'de': {
  'slug': 'youtube-synchronisieren-apps-vergleich',
  'title': 'Apps zum Synchronisieren von YouTube-Videos im Vergleich | DubSee',
  'h1': 'Welche App synchronisiert YouTube-Videos auf Deutsch am besten für dich?',
  'teaser': 'DubSee im Vergleich mit DubMog, myDubber, FyDub und ListenDub.',
  'description': 'DubSee, DubMog, myDubber, FyDub und ListenDub nebeneinander: unterstützte Handys, Datenschutz, Timing der Stimme, kostenlose Nutzung und Preis.',
  'short_h': 'Die kurze Antwort',
  'short': [
   '<strong>Nimm DubSee</strong>, wenn du YouTube-Videos auf Deutsch schauen willst, die Stimme zum Bild passen soll und du deinen Bildschirm nicht teilen möchtest. Die App läuft auf Android und iPhone, auch auf älteren Handys, und du kannst kostenlos anfangen.',
   '<strong>Nimm DubMog oder myDubber</strong>, wenn du Livestreams brauchst. Beide geben an, sie zu unterstützen, DubSee nicht.',
   '<strong>Schau dir FyDub oder ListenDub an</strong>, wenn du nur eine Art von Handy nutzt und einen Einmalpreis auf dem iPhone oder eine optionale Mitgliedschaft auf Android suchst.',
  ],
  'table_h': 'Die Apps nebeneinander',
  'feature': 'Merkmal',
  'why_note': 'Was DubSee anders macht',
  'not_h': 'Was DubSee nicht macht',
  'not': 'DubSee ist für normale YouTube-Videos gemacht. Shorts und Livestreams werden nicht unterstützt, und die App exportiert keine synchronisierte Videodatei. Sieh nach, <a href="../#faq">welche Videos funktionieren</a>.',
  'src_h': 'So ist dieser Vergleich entstanden',
  'src': 'Diese Seite schreibt das DubSee-Team. Die Angaben zu den anderen Apps stammen von deren eigenen Store- oder Produktseiten, Stand {date}. Getestet haben wir die anderen Apps nicht. Preise und Funktionen können sich ändern, also sieh vor dem Kauf auf der verlinkten Seite nach.',
  'faq': [
   ('Welche YouTube-Synchron-Apps nehmen den Bildschirm nicht auf?', 'DubSee nimmt den Bildschirm nicht auf und braucht kein Mikrofon. Auch FyDub und ListenDub beschreiben, dass sie direkt mit dem Video arbeiten. DubMog und myDubber nutzen den Ton, der auf dem Handy läuft.'),
   ('Warum kommt eine live übersetzte Stimme zu spät?', 'Eine App, die den Ton mithört, muss den Satz erst hören, bevor sie ihn übersetzen und sprechen kann. DubMog nennt für den Modus Pro Live zum Beispiel einen Median von 3,3 Sekunden. DubSee folgt den Zeitmarken des Videos, deshalb passt die Stimme zum Bild.'),
   ('Welche App läuft auf Android und iPhone?', 'Von den Apps auf dieser Seite nennen DubSee und DubMog beide Systeme. DubSee läuft ab Android 7.0 und ab iOS 16.4.'),
  ],
 },
 'it': {
  'slug': 'confronto-app-doppiaggio-youtube',
  'title': 'App per doppiare i video di YouTube a confronto | DubSee',
  'h1': 'Quale app scegliere per doppiare i video di YouTube in italiano?',
  'teaser': 'Confronta DubSee con DubMog, myDubber, FyDub e ListenDub.',
  'description': 'DubSee, DubMog, myDubber, FyDub e ListenDub a confronto: telefoni supportati, privacy, tempi della voce, uso gratuito e prezzo.',
  'short_h': 'La risposta breve',
  'short': [
   '<strong>Scegli DubSee</strong> se vuoi guardare i video di YouTube in italiano con la voce a tempo con le immagini e senza condividere lo schermo. Funziona su Android e iPhone, anche su telefoni meno recenti, e puoi iniziare gratis.',
   '<strong>Scegli DubMog o myDubber</strong> se ti servono le dirette. Entrambe dichiarano di supportarle, DubSee no.',
   '<strong>Guarda FyDub o ListenDub</strong> se usi un solo tipo di telefono e preferisci un prezzo una tantum su iPhone o un abbonamento facoltativo su Android.',
  ],
  'table_h': 'Le app fianco a fianco',
  'feature': 'Caratteristica',
  'why_note': 'Che cosa rende diversa DubSee',
  'not_h': 'Che cosa non fa DubSee',
  'not': 'DubSee è pensata per i normali video di YouTube. Non supporta Shorts e dirette e non esporta un file video doppiato. Guarda <a href="../#faq">con quali video funziona</a>.',
  'src_h': 'Come abbiamo fatto questo confronto',
  'src': 'Questa pagina è scritta dal team di DubSee. Abbiamo preso i dati delle altre app dalle loro pagine sugli store o sui siti ufficiali il {date} e non le abbiamo provate. Prezzi e funzioni possono cambiare, quindi controlla la pagina collegata prima di acquistare.',
  'faq': [
   ('Quali app di doppiaggio per YouTube non registrano lo schermo?', 'DubSee non registra lo schermo e non chiede l’accesso al microfono. Anche FyDub e ListenDub spiegano di lavorare a partire dal video. DubMog e myDubber usano l’audio riprodotto sul telefono.'),
   ('Perché la voce tradotta dal vivo arriva in ritardo?', 'Un’app che ascolta l’audio deve sentire la frase prima di tradurla e pronunciarla. DubMog, per esempio, indica una mediana di 3,3 secondi per la modalità Pro Live. DubSee segue i riferimenti temporali del video, quindi la voce è a tempo con le immagini.'),
   ('Quale app funziona sia su Android sia su iPhone?', 'Tra le app di questa pagina, DubSee e DubMog indicano entrambi i sistemi. DubSee funziona con Android 7.0 o versioni successive e con iOS 16.4 o versioni successive.'),
  ],
 },
 'cs': {
  'slug': 'porovnani-aplikaci-dabing-youtube',
  'title': 'Aplikace na dabing videí z YouTube: porovnání | DubSee',
  'h1': 'Jakou aplikaci vybrat na dabing videí z YouTube do češtiny?',
  'teaser': 'Porovnej DubSee s aplikacemi DubMog, myDubber, FyDub a ListenDub.',
  'description': 'DubSee, DubMog, myDubber, FyDub a ListenDub vedle sebe: podporované telefony, soukromí, načasování hlasu, použití zdarma a cena.',
  'short_h': 'Krátká odpověď',
  'short': [
   '<strong>Vyber DubSee</strong>, pokud chceš sledovat videa z YouTube v češtině s hlasem sladěným s obrazem a bez sdílení obrazovky. Funguje na Androidu i iPhonu, také na starších telefonech, a začít můžeš zdarma.',
   '<strong>Vyber DubMog nebo myDubber</strong>, pokud potřebuješ živá vysílání. Obě aplikace uvádějí, že je podporují, DubSee ne.',
   '<strong>Podívej se na FyDub nebo ListenDub</strong>, pokud používáš jen jeden typ telefonu a hledáš jednorázovou cenu na iPhonu nebo volitelné členství na Androidu.',
  ],
  'table_h': 'Aplikace vedle sebe',
  'feature': 'Vlastnost',
  'why_note': 'V čem je DubSee jiný',
  'not_h': 'Co DubSee nedělá',
  'not': 'DubSee je určený pro běžná videa na YouTube. Nepodporuje Shorts ani živá vysílání a nevytváří nadabovaný videosoubor. Podívej se, <a href="../#faq">s jakými videi funguje</a>.',
  'src_h': 'Jak toto porovnání vzniklo',
  'src': 'Tuto stránku píše tým DubSee. Údaje o ostatních aplikacích pocházejí z jejich vlastních stránek v obchodech nebo na webu, stav k {date}. Samotné aplikace jsme nezkoušeli. Ceny a funkce se mohou změnit, proto si před nákupem ověř odkazovanou stránku.',
  'faq': [
   ('Které aplikace na dabing YouTube nenahrávají obrazovku?', 'DubSee nenahrává obrazovku a nežádá o přístup k mikrofonu. Také FyDub a ListenDub popisují, že vycházejí přímo z videa. DubMog a myDubber pracují se zvukem, který hraje v telefonu.'),
   ('Proč se živě překládaný hlas opožďuje?', 'Aplikace, která poslouchá zvuk, musí větu nejdřív slyšet, a teprve potom ji může přeložit a říct. DubMog například u režimu Pro Live uvádí medián 3,3 sekundy. DubSee se řídí časovými značkami videa, takže hlas je sladěný s obrazem.'),
   ('Která aplikace funguje na Androidu i iPhonu?', 'Z aplikací na této stránce uvádějí oba systémy DubSee a DubMog. DubSee funguje na Androidu 7.0 nebo novějším a na iOS 16.4 nebo novějším.'),
  ],
 },
}

CHECKED |= compare_more.CHECKED
ROWS |= compare_more.ROWS
TEXT |= compare_more.TEXT


def _table(lang):
    text = TEXT[lang]
    head = ''.join(
        f'<th scope="col">{app}</th>' if app not in SOURCES
        else f'<th scope="col"><a rel="external nofollow" href="{escape(SOURCES[app])}">{app}</a></th>'
        for app in APPS
    )
    rows = ''.join(
        f'<tr><th scope="row">{escape(row[0])}</th>' + ''.join(f'<td>{escape(cell)}</td>' for cell in row[1:]) + '</tr>'
        for row in ROWS[lang]
    )
    return (f'<div class="compare-scroll" tabindex="0" role="region" aria-label="{escape(text["table_h"])}">'
            f'<table class="compare-table"><thead><tr><th scope="col">{text["feature"]}</th>{head}</tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')


def pair():
    group = {}
    for lang, text in TEXT.items():
        why = STRENGTHS[lang]
        cards = ''.join(f'<h3>{escape(why[k + "_t"])}</h3><p>{escape(why[k + "_b"])}</p>'
                        for k in ('privacy', 'sync', 'budget'))
        youtube = ''
        if 'yt' in text:
            youtube = f'<h2>{text["yt_h"]}</h2><p>{text["yt"].format(youtube=compare_more.YOUTUBE_SOURCE)}</p>'
        body = (
            f'<h2>{text["short_h"]}</h2><ul>' + ''.join(f'<li>{item}</li>' for item in text['short']) + '</ul>'
            f'<h2>{text["table_h"]}</h2>{_table(lang)}'
            f'{youtube}'
            f'<h2>{text["why_note"]}</h2>{cards}'
            f'<h2>{text["not_h"]}</h2><p>{text["not"]}</p>'
            f'<h2>{text["src_h"]}</h2><p>{text["src"].format(date=CHECKED[lang])}</p>'
        )
        group[lang] = {key: text[key] for key in ('slug', 'title', 'h1', 'teaser', 'description', 'faq')} | {'body': body}
    return group
