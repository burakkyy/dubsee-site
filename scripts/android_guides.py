"""Android dubbing guide in priority languages. English and Turkish live in guides.py."""
from html import escape
from strengths import STRENGTHS

# Guide index heading, breadcrumb, questions, related links, unused, Open Graph locale.
LABELS = {
 'cs': ('YouTube v češtině', 'Domů', 'Časté dotazy', 'Další informace', '', 'cs_CZ'),
 'ro': ('YouTube în română', 'Acasă', 'Întrebări frecvente', 'Mai multe despre DubSee', '', 'ro_RO'),
 'hu': ('YouTube magyarul', 'Kezdőlap', 'Gyakori kérdések', 'További tudnivalók', '', 'hu_HU'),
 'sk': ('YouTube v slovenčine', 'Domov', 'Časté otázky', 'Ďalšie informácie', '', 'sk_SK'),
 'hr': ('YouTube na hrvatskom', 'Početna', 'Česta pitanja', 'Više o aplikaciji DubSee', '', 'hr_HR'),
 'bg': ('YouTube на български', 'Начало', 'Често задавани въпроси', 'Още за DubSee', '', 'bg_BG'),
 'sv': ('YouTube på svenska', 'Startsida', 'Vanliga frågor', 'Mer om DubSee', '', 'sv_SE'),
 'da': ('YouTube på dansk', 'Forside', 'Ofte stillede spørgsmål', 'Mere om DubSee', '', 'da_DK'),
 'fi': ('YouTube suomeksi', 'Etusivu', 'Usein kysyttyä', 'Lisää DubSeestä', '', 'fi_FI'),
 'el': ('YouTube στα ελληνικά', 'Αρχική', 'Συχνές ερωτήσεις', 'Περισσότερα για το DubSee', '', 'el_GR'),
}

FIELDS = ('slug', 'title', 'h1', 'description', 'steps_h', 'install', 'share', 'choose',
          'tips_h', 'tip1', 'tip2', 'fix_h', 'fix', 'q', 'a')

RAW = {
 'cs': """youtube-cesky-na-androidu
YouTube česky na Androidu: dabing videí | DubSee
Jak poslouchat YouTube česky na Androidu?
S aplikací DubSee si na telefonu s Androidem pustíš anglické video z YouTube s českým hlasem. Stačí sdílet odkaz, vybrat češtinu a spustit přehrávání.
Tři kroky k českému hlasu
Nainstaluj si DubSee z Google Play na telefon s Androidem 7.0 nebo novějším.
Otevři video na YouTube, klepni na Sdílet a vyber DubSee. Pokud aplikaci v seznamu nevidíš, zkopíruj odkaz a vlož ho do DubSee.
Zvol češtinu a hlas, který se ti líbí, a spusť přehrávání.
Nastavení podle toho, co sleduješ
U návodu na opravu nech video běžet normální rychlostí a ztlum původní zvuk. Uslyšíš jasně český výklad a očima můžeš sledovat ruce v záběru.
U dlouhého rozhovoru zkus režim Podcast. Přehrávač upraví rychlost videa podle toho, jak dlouho trvá vyslovit překlad. Režim můžeš kdykoli vypnout.
Když hlas neslyšíš
Zkontroluj, jestli je dabing zapnutý, jakou hlasitost mají média v telefonu a jaký jazyk je vybraný. Potom zkus jiné video. Některá videa jejich autoři nepovolují přehrávat mimo YouTube.
Jakou verzi Androidu potřebuji?
Stačí Android 7.0 nebo novější. DubSee najdeš i v App Store pro iPhone se systémem iOS 16.4 nebo novějším.""",
 'ro': """youtube-in-romana-pe-android
YouTube în română pe Android: dublaj video | DubSee
Cum asculți YouTube în română pe Android?
Cu DubSee poți urmări pe telefonul Android un videoclip YouTube în engleză cu voce în română. Distribui linkul, alegi româna și apeși redare.
Trei pași până la vocea în română
Instalează DubSee din Google Play pe un telefon cu Android 7.0 sau mai nou.
Deschide videoclipul în YouTube, apasă Distribuie și alege DubSee. Dacă aplicația nu apare în listă, copiază linkul și lipește-l în DubSee.
Alege româna și vocea care îți place, apoi pornește redarea.
Setări potrivite pentru ce urmărești
La un tutorial de reparații, lasă videoclipul la viteza normală și redu sunetul original. Auzi clar explicația în română și poți urmări mâinile din imagine.
La un interviu lung, încearcă modul Podcast. Playerul adaptează viteza videoclipului la timpul necesar pentru rostirea traducerii. Poți opri modul oricând.
Dacă nu auzi vocea
Verifică dacă dublajul este pornit, volumul media al telefonului și limba aleasă. Apoi încearcă alt videoclip. Unii autori nu permit redarea în afara YouTube.
De ce versiune de Android am nevoie?
Este suficient Android 7.0 sau o versiune mai nouă. DubSee există și în App Store, pentru iPhone cu iOS 16.4 sau mai nou.""",
 'hu': """youtube-magyarul-androidon
YouTube magyarul Androidon: videók szinkronnal | DubSee
Hogyan hallgathatsz YouTube-videókat magyarul Androidon?
A DubSee segítségével magyar hanggal nézheted az angol YouTube-videókat androidos telefonon. Megosztod a linket, kiválasztod a magyart, és elindítod.
Három lépés a magyar hangig
Telepítsd a DubSee-t a Google Playből egy Android 7.0 vagy újabb rendszerű telefonra.
Nyisd meg a videót a YouTube-ban, koppints a Megosztás gombra, és válaszd a DubSee-t. Ha nem látod a listában, másold ki a linket, és illeszd be a DubSee-be.
Válaszd a magyar nyelvet és a neked tetsző hangot, majd indítsd el a lejátszást.
Beállítások ahhoz, amit nézel
Egy szerelési útmutatónál hagyd a videót normál sebességen, és halkítsd le az eredeti hangot. Tisztán hallod a magyar magyarázatot, közben figyelheted a kezeket a képen.
Hosszú interjúnál próbáld ki a Podcast módot. A lejátszó ahhoz igazítja a videó sebességét, mennyi idő kell a fordítás kimondásához. A módot bármikor kikapcsolhatod.
Ha nem hallod a hangot
Ellenőrizd, hogy be van-e kapcsolva a szinkron, mekkora a telefon médiahangereje, és melyik nyelv van kiválasztva. Utána próbálj ki egy másik videót. Néhány készítő nem engedi a lejátszást a YouTube-on kívül.
Melyik Android-verzió kell hozzá?
Android 7.0 vagy újabb elég. A DubSee az App Store-ban is elérhető, iOS 16.4 vagy újabb rendszerű iPhone-ra.""",
 'el': """youtube-sta-ellinika-se-android
YouTube στα ελληνικά σε Android: μεταγλώττιση | DubSee
Πώς να ακούς βίντεο YouTube στα ελληνικά σε Android;
Με το DubSee βλέπεις στο κινητό Android ένα αγγλικό βίντεο YouTube με ελληνική φωνή. Κοινοποιείς τον σύνδεσμο, διαλέγεις ελληνικά και πατάς αναπαραγωγή.
Τρία βήματα για ελληνική φωνή
Εγκατάστησε το DubSee από το Google Play σε κινητό με Android 7.0 ή νεότερο.
Άνοιξε το βίντεο στο YouTube, πάτησε Κοινοποίηση και διάλεξε DubSee. Αν δεν το βλέπεις στη λίστα, αντίγραψε τον σύνδεσμο και επικόλλησέ τον στο DubSee.
Διάλεξε ελληνικά και τη φωνή που σου αρέσει και ξεκίνα την αναπαραγωγή.
Ρυθμίσεις ανάλογα με αυτό που βλέπεις
Σε έναν οδηγό επισκευής άφησε το βίντεο στην κανονική ταχύτητα και χαμήλωσε τον αρχικό ήχο. Ακούς καθαρά την εξήγηση στα ελληνικά και παρακολουθείς τα χέρια στην εικόνα.
Σε μια μεγάλη συνέντευξη δοκίμασε τη λειτουργία Podcast. Το πρόγραμμα αναπαραγωγής προσαρμόζει την ταχύτητα του βίντεο στον χρόνο που χρειάζεται η μετάφραση. Μπορείς να την κλείσεις όποτε θέλεις.
Αν δεν ακούς τη φωνή
Έλεγξε αν είναι ανοιχτή η μεταγλώττιση, την ένταση πολυμέσων του κινητού και τη γλώσσα που διάλεξες. Μετά δοκίμασε άλλο βίντεο. Ορισμένοι δημιουργοί δεν επιτρέπουν την αναπαραγωγή εκτός YouTube.
Ποια έκδοση Android χρειάζομαι;
Αρκεί Android 7.0 ή νεότερο. Το DubSee υπάρχει και στο App Store για iPhone με iOS 16.4 ή νεότερο.""",
 'de': """youtube-auf-deutsch-android-app
YouTube auf Deutsch hören: App für Android | DubSee
Mit welcher Android-App höre ich YouTube-Videos auf Deutsch?
Mit DubSee schaust du englische YouTube-Videos auf dem Android-Handy mit deutscher Stimme. Link teilen, Deutsch wählen, abspielen.
In drei Schritten zur deutschen Stimme
Installiere DubSee aus Google Play auf einem Handy mit Android 7.0 oder neuer.
Öffne das Video in YouTube, tippe auf „Teilen“ und wähle DubSee. Fehlt die App in der Liste, kopiere den Link und füge ihn in DubSee ein.
Wähle Deutsch und eine Stimme, die dir gefällt, und starte die Wiedergabe.
Einstellungen für Anleitungen und Interviews
Lass eine Reparaturanleitung in normalem Tempo laufen und stell den Originalton leiser. So hörst du die Erklärung klar auf Deutsch und behältst die Handgriffe im Blick.
Bei einem langen Interview hilft der Podcast-Modus. Der Player passt das Tempo des Videos daran an, wie lange die Übersetzung zum Sprechen braucht. Du kannst den Modus jederzeit ausschalten.
Wenn du keine Stimme hörst
Prüfe, ob die Synchronstimme eingeschaltet ist, wie laut die Medien am Handy eingestellt sind und welche Sprache gewählt ist. Teste danach ein anderes Video. Manche Kanäle erlauben die Wiedergabe außerhalb von YouTube nicht.
Welche Android-Version brauche ich?
Android 7.0 oder neuer genügt. Für das iPhone gibt es DubSee im App Store, ab iOS 16.4.""",
 'es': """app-android-youtube-en-espanol
App Android para escuchar YouTube en español | DubSee
¿Qué app de Android sirve para doblar vídeos de YouTube al español?
Con DubSee ves en tu móvil Android un vídeo de YouTube en inglés con voz en español. Compartes el enlace, eliges español y le das al play.
Tres pasos para oírlo en español
Instala DubSee desde Google Play en un móvil con Android 7.0 o posterior.
Abre el vídeo en YouTube, pulsa Compartir y elige DubSee. Si no aparece en la lista, copia el enlace y pégalo en DubSee.
Elige español y la voz que más te guste, y empieza a reproducir.
Ajustes según lo que estés viendo
En un tutorial de reparación, deja el vídeo a velocidad normal y baja el audio original. Oirás la explicación en español con claridad mientras sigues las manos en la imagen.
En una entrevista larga, prueba el modo Podcast. El reproductor adapta la velocidad del vídeo a lo que tarda en decirse la traducción. Puedes desactivarlo cuando quieras.
Si no oyes la voz
Comprueba que el doblaje esté activado, el volumen multimedia del móvil y el idioma elegido. Después prueba con otro vídeo. Algunos canales no permiten la reproducción fuera de YouTube.
¿Qué versión de Android necesito?
Basta con Android 7.0 o posterior. DubSee también está en el App Store para iPhone con iOS 16.4 o posterior.""",
 'it': """app-android-youtube-in-italiano
App Android per ascoltare YouTube in italiano | DubSee
Quale app Android doppia i video di YouTube in italiano?
Con DubSee guardi sul telefono Android un video di YouTube in inglese con una voce in italiano. Condividi il link, scegli italiano e premi play.
Tre passaggi per la voce in italiano
Installa DubSee da Google Play su un telefono con Android 7.0 o versioni successive.
Apri il video su YouTube, tocca Condividi e scegli DubSee. Se l’app non è nell’elenco, copia il link e incollalo in DubSee.
Scegli italiano e la voce che preferisci, poi avvia la riproduzione.
Impostazioni in base a cosa guardi
Per un tutorial di riparazione lascia il video a velocità normale e abbassa l’audio originale. Senti bene la spiegazione in italiano e intanto segui le mani sullo schermo.
Per una lunga intervista prova la modalità Podcast. Il lettore adatta la velocità del video al tempo che serve per pronunciare la traduzione. Puoi disattivarla quando vuoi.
Se non senti la voce
Controlla che il doppiaggio sia attivo, il volume dei contenuti multimediali e la lingua scelta. Poi prova con un altro video. Alcuni canali non consentono la riproduzione fuori da YouTube.
Quale versione di Android serve?
Basta Android 7.0 o una versione successiva. DubSee è disponibile anche sull’App Store per iPhone con iOS 16.4 o successivo.""",
 'pt-br': """app-android-dublar-youtube-em-portugues
App Android para dublar vídeos do YouTube | DubSee
Qual app de Android dubla vídeos do YouTube em português?
Com o DubSee você assiste no celular Android a um vídeo do YouTube em inglês com voz em português. Compartilhe o link, escolha português e dê o play.
Três passos para ouvir em português
Instale o DubSee pelo Google Play em um celular com Android 7.0 ou mais recente.
Abra o vídeo no YouTube, toque em Compartilhar e escolha o DubSee. Se o app não aparecer na lista, copie o link e cole no DubSee.
Escolha português e a voz de que você mais gosta e comece a reprodução.
Ajustes para cada tipo de vídeo
Em um tutorial de conserto, deixe o vídeo na velocidade normal e abaixe o áudio original. Você ouve a explicação em português com clareza e acompanha as mãos na imagem.
Em uma entrevista longa, experimente o modo Podcast. O player adapta a velocidade do vídeo ao tempo necessário para falar a tradução. Dá para desativar quando quiser.
Se você não ouvir a voz
Confira se a dublagem está ativada, o volume de mídia do celular e o idioma escolhido. Depois teste outro vídeo. Alguns canais não permitem a reprodução fora do YouTube.
De qual versão do Android eu preciso?
Basta o Android 7.0 ou mais recente. O DubSee também está na App Store para iPhone com iOS 16.4 ou mais recente.""",
 'fr': """application-android-youtube-en-francais
Application Android pour écouter YouTube en français | DubSee
Quelle application Android double les vidéos YouTube en français ?
Avec DubSee, regardez sur votre téléphone Android une vidéo YouTube en anglais avec une voix française. Partagez le lien, choisissez le français et lancez la lecture.
Trois étapes pour l’écouter en français
Installez DubSee depuis Google Play sur un téléphone équipé d’Android 7.0 ou version ultérieure.
Ouvrez la vidéo dans YouTube, appuyez sur Partager et choisissez DubSee. Si l’application n’apparaît pas dans la liste, copiez le lien et collez-le dans DubSee.
Choisissez le français et la voix qui vous plaît, puis lancez la lecture.
Des réglages adaptés à ce que vous regardez
Pour un tutoriel de réparation, gardez la vidéo à vitesse normale et baissez le son d’origine. Vous entendez clairement l’explication en français tout en suivant les gestes à l’écran.
Pour un long entretien, essayez le mode Podcast. Le lecteur adapte la vitesse de la vidéo au temps nécessaire pour dire la traduction. Vous pouvez le désactiver à tout moment.
Si vous n’entendez pas la voix
Vérifiez que le doublage est activé, puis le volume multimédia du téléphone et la langue choisie. Essayez ensuite une autre vidéo. Certaines chaînes n’autorisent pas la lecture en dehors de YouTube.
Quelle version d’Android faut-il ?
Android 7.0 ou une version ultérieure suffit. DubSee est aussi sur l’App Store pour les iPhone sous iOS 16.4 ou version ultérieure.""",
 'nl': """android-app-youtube-in-het-nederlands
Android-app om YouTube in het Nederlands te horen | DubSee
Met welke Android-app hoor je YouTube-video’s in het Nederlands?
Met DubSee kijk je op je Android-telefoon naar een Engelse YouTube-video met een Nederlandse stem. Deel de link, kies Nederlands en druk op afspelen.
In drie stappen naar een Nederlandse stem
Installeer DubSee via Google Play op een telefoon met Android 7.0 of nieuwer.
Open de video in YouTube, tik op Delen en kies DubSee. Staat de app niet in de lijst, kopieer dan de link en plak die in DubSee.
Kies Nederlands en een stem die je prettig vindt en start de video.
Instellingen die passen bij wat je kijkt
Laat een reparatievideo op normale snelheid lopen en zet het originele geluid zachter. Je hoort de uitleg duidelijk in het Nederlands en houdt je ogen op de handen in beeld.
Probeer bij een lang interview de Podcast-modus. De speler past de snelheid van de video aan de tijd aan die nodig is om de vertaling uit te spreken. Je kunt de modus altijd uitzetten.
Als je geen stem hoort
Controleer of de nasynchronisatie aanstaat, hoe hard het mediavolume van je telefoon staat en welke taal is gekozen. Probeer daarna een andere video. Sommige kanalen staan afspelen buiten YouTube niet toe.
Welke Android-versie heb ik nodig?
Android 7.0 of nieuwer is genoeg. DubSee staat ook in de App Store voor iPhones met iOS 16.4 of nieuwer.""",
 'pl': """aplikacja-android-youtube-po-polsku
Aplikacja na Androida: YouTube po polsku z lektorem | DubSee
Jaka aplikacja na Androida czyta filmy z YouTube po polsku?
Z DubSee obejrzysz na telefonie z Androidem angielski film z YouTube z polskim głosem. Udostępnij link, wybierz polski i włącz odtwarzanie.
Trzy kroki do polskiego głosu
Zainstaluj DubSee z Google Play na telefonie z Androidem 7.0 lub nowszym.
Otwórz film w YouTube, wybierz Udostępnij, a potem DubSee. Jeśli nie widzisz aplikacji na liście, skopiuj link i wklej go w DubSee.
Wybierz język polski i głos, który ci odpowiada, a potem włącz film.
Ustawienia do tego, co oglądasz
Przy poradniku o naprawie zostaw normalną prędkość filmu i ścisz oryginalny dźwięk. Wyraźnie słyszysz objaśnienia po polsku, a wzrokiem śledzisz ręce na ekranie.
Przy długim wywiadzie wypróbuj tryb Podcast. Odtwarzacz dopasowuje prędkość filmu do czasu potrzebnego na wypowiedzenie tłumaczenia. Tryb możesz wyłączyć w każdej chwili.
Gdy nie słychać głosu
Sprawdź, czy dubbing jest włączony, jaka jest głośność multimediów w telefonie i jaki język został wybrany. Potem spróbuj z innym filmem. Niektóre kanały nie pozwalają na odtwarzanie poza YouTube.
Jaka wersja Androida jest potrzebna?
Wystarczy Android 7.0 lub nowszy. DubSee jest też w App Store na iPhone’a z systemem iOS 16.4 lub nowszym.""",
 'sk': """youtube-po-slovensky-na-androide
YouTube po slovensky na Androide: dabing videí | DubSee
Ako počúvať YouTube po slovensky na Androide?
S aplikáciou DubSee si na telefóne s Androidom pustíš anglické video z YouTube so slovenským hlasom. Stačí zdieľať odkaz, vybrať slovenčinu a spustiť prehrávanie.
Tri kroky k slovenskému hlasu
Nainštaluj si DubSee z Google Play na telefón s Androidom 7.0 alebo novším.
Otvor video na YouTube, ťukni na Zdieľať a vyber DubSee. Ak aplikáciu v zozname nevidíš, skopíruj odkaz a vlož ho do DubSee.
Zvoľ slovenčinu a hlas, ktorý sa ti páči, a spusti prehrávanie.
Nastavenia podľa toho, čo pozeráš
Pri návode na opravu nechaj video bežať normálnou rýchlosťou a stíš pôvodný zvuk. Slovenský výklad budeš počuť jasne a očami môžeš sledovať ruky v zábere.
Pri dlhom rozhovore vyskúšaj režim Podcast. Prehrávač prispôsobí rýchlosť videa tomu, ako dlho trvá vysloviť preklad. Režim môžeš kedykoľvek vypnúť.
Keď hlas nepočuješ
Skontroluj, či je dabing zapnutý, akú hlasitosť majú médiá v telefóne a aký jazyk je vybraný. Potom skús iné video. Niektoré kanály nepovoľujú prehrávanie mimo YouTube.
Akú verziu Androidu potrebujem?
Stačí Android 7.0 alebo novší. DubSee nájdeš aj v App Store pre iPhone so systémom iOS 16.4 alebo novším.""",
 'hr': """youtube-na-hrvatskom-na-androidu
YouTube na hrvatskom na Androidu: sinkronizacija | DubSee
Kako slušati YouTube na hrvatskom na Androidu?
Uz DubSee na Android telefonu gledaš engleski video s YouTubea uz hrvatski glas. Podijeli poveznicu, odaberi hrvatski i pokreni reprodukciju.
Tri koraka do hrvatskog glasa
Instaliraj DubSee s Google Playa na telefon s Androidom 7.0 ili novijim.
Otvori video na YouTubeu, dodirni Dijeli i odaberi DubSee. Ako aplikaciju ne vidiš na popisu, kopiraj poveznicu i zalijepi je u DubSee.
Odaberi hrvatski i glas koji ti se sviđa pa pokreni reprodukciju.
Postavke prema onome što gledaš
Kad gledaš upute za popravak, ostavi video na normalnoj brzini i stišaj izvorni zvuk. Jasno čuješ objašnjenje na hrvatskom, a pogledom pratiš ruke na snimci.
Za dug intervju isprobaj način Podcast. Reproduktor prilagođava brzinu videa vremenu potrebnom da se prijevod izgovori. Način možeš isključiti kad god želiš.
Ako ne čuješ glas
Provjeri je li sinkronizacija uključena, kolika je glasnoća medija na telefonu i koji je jezik odabran. Zatim isprobaj drugi video. Neki kanali ne dopuštaju reprodukciju izvan YouTubea.
Koju verziju Androida trebam?
Dovoljan je Android 7.0 ili noviji. DubSee postoji i u trgovini App Store za iPhone s iOS-om 16.4 ili novijim.""",
 'bg': """youtube-na-balgarski-na-android
YouTube на български на Android: дублаж на видеа | DubSee
Как да слушаш YouTube на български на Android?
С DubSee гледаш на телефона си с Android английско видео от YouTube с български глас. Споделяш линка, избираш български и пускаш видеото.
Три стъпки до българския глас
Инсталирай DubSee от Google Play на телефон с Android 7.0 или по-нова версия.
Отвори видеото в YouTube, докосни „Споделяне“ и избери DubSee. Ако не виждаш приложението в списъка, копирай линка и го постави в DubSee.
Избери български и глас, който ти харесва, и пусни видеото.
Настройки според това, което гледаш
При видео за ремонт остави нормалната скорост и намали оригиналния звук. Чуваш ясно обяснението на български, а с очи следиш ръцете на екрана.
При дълго интервю опитай режима Podcast. Плейърът съобразява скоростта на видеото с времето, нужно за изговаряне на превода. Можеш да изключиш режима по всяко време.
Ако не чуваш гласа
Провери дали дублажът е включен, колко е силен звукът за мултимедия на телефона и кой език е избран. После опитай с друго видео. Някои канали не позволяват възпроизвеждане извън YouTube.
Коя версия на Android ми трябва?
Достатъчна е Android 7.0 или по-нова. DubSee има и в App Store за iPhone с iOS 16.4 или по-нова версия.""",
 'sv': """youtube-pa-svenska-android-app
YouTube på svenska: app för Android | DubSee
Vilken Android-app dubbar YouTube-videor till svenska?
Med DubSee ser du en engelsk YouTube-video med svensk röst på din Androidtelefon. Dela länken, välj svenska och tryck på spela.
Tre steg till en svensk röst
Installera DubSee från Google Play på en telefon med Android 7.0 eller senare.
Öppna videon i YouTube, tryck på Dela och välj DubSee. Om appen inte syns i listan kopierar du länken och klistrar in den i DubSee.
Välj svenska och en röst du gillar och starta uppspelningen.
Inställningar som passar det du tittar på
När du följer en reparationsguide kan du låta videon gå i normal hastighet och sänka originalljudet. Då hör du förklaringen tydligt på svenska och kan hålla blicken på händerna i bild.
Prova Podcast-läget för en lång intervju. Spelaren anpassar videons hastighet efter hur lång tid det tar att säga översättningen. Du kan stänga av läget när du vill.
Om du inte hör rösten
Kontrollera att dubbningen är på, telefonens medievolym och vilket språk som är valt. Prova sedan en annan video. En del kanaler tillåter inte uppspelning utanför YouTube.
Vilken Android-version behöver jag?
Android 7.0 eller senare räcker. DubSee finns också i App Store för iPhone med iOS 16.4 eller senare.""",
 'da': """youtube-paa-dansk-android-app
YouTube på dansk: app til Android | DubSee
Hvilken Android-app dubber YouTube-videoer til dansk?
Med DubSee ser du en engelsk YouTube-video med dansk stemme på din Android-telefon. Del linket, vælg dansk, og tryk på afspil.
Tre trin til en dansk stemme
Installer DubSee fra Google Play på en telefon med Android 7.0 eller nyere.
Åbn videoen i YouTube, tryk på Del, og vælg DubSee. Hvis appen ikke er på listen, kan du kopiere linket og indsætte det i DubSee.
Vælg dansk og en stemme, du kan lide, og start afspilningen.
Indstillinger, der passer til det, du ser
Når du følger en reparationsvideo, kan du lade den køre i normal hastighed og skrue ned for den originale lyd. Så hører du forklaringen tydeligt på dansk og kan holde øje med hænderne på skærmen.
Prøv Podcast-tilstand til et langt interview. Afspilleren tilpasser videoens hastighed til den tid, det tager at sige oversættelsen. Du kan altid slå tilstanden fra.
Hvis du ikke kan høre stemmen
Tjek, om dubbingen er slået til, telefonens medielydstyrke, og hvilket sprog der er valgt. Prøv derefter en anden video. Nogle kanaler tillader ikke afspilning uden for YouTube.
Hvilken Android-version skal jeg have?
Android 7.0 eller nyere er nok. DubSee findes også i App Store til iPhone med iOS 16.4 eller nyere.""",
 'fi': """youtube-suomeksi-androidilla
YouTube suomeksi Androidilla: videoiden dubbaus | DubSee
Miten kuuntelet YouTubea suomeksi Androidilla?
DubSeellä katsot englanninkielisen YouTube-videon Android-puhelimella suomenkielisen äänen kanssa. Jaa linkki, valitse suomi ja paina toistoa.
Kolme vaihetta suomenkieliseen ääneen
Asenna DubSee Google Playsta puhelimeen, jossa on Android 7.0 tai uudempi.
Avaa video YouTubessa, napauta Jaa ja valitse DubSee. Jos sovellus ei näy luettelossa, kopioi linkki ja liitä se DubSeehen.
Valitse suomi ja mieleisesi ääni ja käynnistä toisto.
Asetukset sen mukaan, mitä katsot
Kun katsot korjausohjetta, pidä videon nopeus normaalina ja hiljennä alkuperäistä ääntä. Kuulet selityksen selvästi suomeksi ja voit seurata katseellasi käsien liikkeitä.
Kokeile pitkään haastatteluun Podcast-tilaa. Soitin sovittaa videon nopeuden siihen, kauanko käännöksen lausuminen kestää. Voit poistaa tilan käytöstä milloin tahansa.
Jos ääntä ei kuulu
Tarkista, että dubbaus on päällä, sekä puhelimen median äänenvoimakkuus ja valittu kieli. Kokeile sitten toista videota. Kaikki kanavat eivät salli toistoa YouTuben ulkopuolella.
Mikä Android-versio tarvitaan?
Android 7.0 tai uudempi riittää. DubSee on saatavilla myös App Storesta iPhonelle, jossa on iOS 16.4 tai uudempi.""",
}


def entries():
    for code, block in RAW.items():
        lines = block.split('\n')
        if len(lines) != len(FIELDS):
            raise SystemExit(f'android guide {code}: expected {len(FIELDS)} lines, got {len(lines)}')
        row = {key: escape(value, quote=False) for key, value in zip(FIELDS, lines)}
        plain = dict(zip(FIELDS, lines))
        why = STRENGTHS[code]
        cards = ''.join(f'<h3>{escape(why[k + "_t"])}</h3><p>{escape(why[k + "_b"])}</p>'
                        for k in ('privacy', 'sync', 'budget'))
        body = (
            f'<h2>{row["steps_h"]}</h2><ol><li>{row["install"]}</li><li>{row["share"]}</li><li>{row["choose"]}</li></ol>'
            f'<h2>{escape(why["why"])}</h2>{cards}'
            f'<h2>{row["tips_h"]}</h2><p>{row["tip1"]}</p><p>{row["tip2"]}</p>'
            f'<h2>{row["fix_h"]}</h2><p>{row["fix"]}</p>'
        )
        yield code, dict(slug=plain['slug'], title=plain['title'], h1=plain['h1'],
                         description=plain['description'], teaser=plain['description'], body=body,
                         faq=[(plain['q'], plain['a']), (why['every_q'], why['every_a'])])
