"""Android dubbing guide in priority languages. English and Turkish live in guides.py."""
from html import escape
from strengths import STRENGTHS

# Guide index heading, breadcrumb, questions, related links, unused, Open Graph locale.
LABELS = {
 'cs': ('YouTube v češtině', 'Domů', 'Časté dotazy', 'Další informace', '', 'cs_CZ'),
 'ro': ('YouTube în română', 'Acasă', 'Întrebări frecvente', 'Mai multe despre DubSee', '', 'ro_RO'),
 'hu': ('YouTube magyarul', 'Kezdőlap', 'Gyakori kérdések', 'További tudnivalók', '', 'hu_HU'),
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
