"""Pages for people who search for a YouTube translation they can hear.

Only languages where that search has its own wording. There is no English or
Turkish edition, so this group has no x-default. YouTube's dubbing languages
were read on 30 December 2026: https://support.google.com/youtube/answer/15569972
"""
from html import escape

FIELDS = ('slug', 'title', 'h1', 'teaser', 'description', 'ways_h', 'w1_t', 'w1', 'w2_t', 'w2', 'w3_t', 'w3',
          'steps_h', 's1', 's2', 's3', 'use_h', 'u1', 'u2', 'q1', 'a1', 'q2', 'a2', 'q3', 'a3', 'q4', 'a4')

RAW = {
 'es': """traducir-video-youtube-a-voz
Traducir vídeos de YouTube a voz en español | DubSee
¿Cómo traducir un vídeo de YouTube a voz en español?
Tres formas de traducir un vídeo de YouTube y cuál te da una voz en español.
Para oír la traducción en vez de leerla, comparte el vídeo con DubSee en Android o iPhone y elige español. La voz avanza con la imagen y puedes empezar gratis.
Tres formas de traducir un vídeo de YouTube
La pista de audio de YouTube
Algunos canales ofrecen el vídeo ya doblado. Abre los ajustes del reproductor, entra en «Pista de audio» y busca español. Si está, no necesitas nada más. Si no aparece, ese vídeo no tiene voz en español dentro de YouTube.
Los subtítulos traducidos
YouTube puede traducir el texto que ves en pantalla, pero sigues oyendo la voz original. Sirve para una consulta rápida. En un tutorial te obliga a elegir entre leer y mirar lo que hacen las manos.
Una voz en español con DubSee
DubSee traduce el vídeo y lo lee en voz alta en español mientras lo ves. Sigue las marcas de tiempo del propio vídeo, así que cada frase suena en su momento. No graba la pantalla ni usa el micrófono.
Pasar un vídeo a voz en español, paso a paso
En la app de YouTube, abre el vídeo y pulsa Compartir.
Elige DubSee en la lista. Si no lo ves, copia el enlace y pégalo en la app.
Selecciona español, dale al play y ajusta el volumen de la voz original y el de la traducción por separado.
Cuándo compensa escuchar en vez de leer
En una receta, una reparación o un ejercicio necesitas los ojos en la imagen. Con la voz en español puedes seguir cada gesto sin parar el vídeo para leer.
En una charla o una entrevista larga puedes dejar el móvil a un lado y escuchar. El modo Podcast adapta la velocidad del vídeo a lo que tarda en decirse la traducción.
¿Puedo traducir un vídeo de YouTube a voz gratis?
Sí, puedes usar DubSee gratis. DubSee Pro ofrece 10 voces y doblaje ilimitado. Los precios aparecen en la app.
¿Solo traduce vídeos en inglés?
No. También puedes escuchar en español vídeos en otros idiomas, por ejemplo en alemán, japonés o turco.
¿Es la voz de la persona que habla?
No. DubSee lee la traducción con una voz de inteligencia artificial que eliges en la app. No copia la voz de quien habla.
¿Funciona con cualquier vídeo?
Funciona con la gran mayoría de los vídeos de YouTube. No admite Shorts, directos ni vídeos bloqueados en otras apps, y los pocos vídeos sin ningún subtítulo no se pueden doblar.""",
 'pt-br': """traduzir-video-youtube-com-voz
Traduzir vídeo do YouTube com voz em português | DubSee
Como traduzir um vídeo do YouTube com voz em português?
Três jeitos de traduzir um vídeo do YouTube e qual deles fala português com você.
Para ouvir a tradução em vez de ler, compartilhe o vídeo com o DubSee no Android ou iPhone e escolha português. A voz acompanha a imagem e dá para começar de graça.
Três jeitos de traduzir um vídeo do YouTube
A faixa de áudio do YouTube
Alguns canais já oferecem o vídeo dublado. Abra as configurações do player, toque em “Faixa de áudio” e procure português. Se estiver lá, é só escolher. Se não estiver, aquele vídeo não tem voz em português no YouTube.
As legendas traduzidas
O YouTube consegue traduzir o texto da tela, mas a voz continua no idioma original. Resolve para tirar uma dúvida rápida. Em uma aula prática, você acaba dividindo a atenção entre ler e olhar o que está sendo feito.
Uma voz em português com o DubSee
O DubSee traduz o vídeo e fala a tradução em português enquanto você assiste. Ele segue as marcações de tempo do próprio vídeo, então cada frase entra na hora certa. Não grava a tela nem usa o microfone.
Passo a passo para ouvir em português
No app do YouTube, abra o vídeo e toque em Compartilhar.
Escolha o DubSee na lista. Se ele não aparecer, copie o link e cole no app.
Selecione português, dê o play e ajuste separadamente o volume da voz original e o da tradução.
Quando vale mais a pena ouvir do que ler
Em uma receita, um conserto ou um treino, você precisa olhar para a imagem. Com a voz em português, dá para acompanhar cada movimento sem pausar para ler.
Em uma palestra ou entrevista longa, você pode deixar o celular de lado e só escutar. O modo Podcast ajusta a velocidade do vídeo ao tempo que a tradução leva para ser falada.
Dá para traduzir vídeo do YouTube com voz de graça?
Sim, você pode usar o DubSee de graça. O DubSee Pro oferece 10 vozes e dublagem ilimitada. Os preços aparecem no app.
Só funciona com vídeos em inglês?
Não. Você também pode ouvir em português vídeos em outros idiomas, como espanhol, japonês ou alemão.
A voz é a da pessoa que está falando?
Não. O DubSee lê a tradução com uma voz de inteligência artificial que você escolhe no app. Ele não copia a voz de quem fala.
Funciona com qualquer vídeo?
Funciona com a grande maioria dos vídeos do YouTube. Shorts, transmissões ao vivo e vídeos bloqueados em outros apps não são compatíveis, e os raros vídeos sem nenhuma legenda não podem ser dublados.""",
 'de': """youtube-video-uebersetzen-mit-stimme
YouTube-Video auf Deutsch übersetzen, mit Stimme | DubSee
Wie übersetze ich ein YouTube-Video mit Stimme ins Deutsche?
Drei Wege, ein YouTube-Video zu übersetzen, und welcher dir eine deutsche Stimme gibt.
Wenn du die Übersetzung hören statt lesen willst, teile das Video auf Android oder iPhone mit DubSee und wähle Deutsch. Die Stimme läuft mit dem Bild, und du kannst kostenlos anfangen.
Drei Wege, ein YouTube-Video zu übersetzen
Die Tonspur von YouTube
Manche Kanäle bieten ihr Video schon synchronisiert an. Öffne die Einstellungen im Player, tippe auf „Audiotrack“ und suche nach Deutsch. Ist es dabei, brauchst du nichts weiter. Fehlt es, hat dieses Video auf YouTube keine deutsche Stimme.
Übersetzte Untertitel
YouTube kann den Text am Bildschirm übersetzen, die Stimme bleibt aber im Original. Für eine kurze Info reicht das. Bei einer Anleitung musst du dich entscheiden, ob du liest oder auf die Handgriffe schaust.
Eine deutsche Stimme mit DubSee
DubSee übersetzt das Video und spricht die Übersetzung auf Deutsch, während du zuschaust. Die App folgt den Zeitmarken des Videos, so kommt jeder Satz an seiner Stelle. Sie nimmt den Bildschirm nicht auf und braucht kein Mikrofon.
So bekommst du die deutsche Stimme
Öffne das Video in der YouTube-App und tippe auf „Teilen“.
Wähle DubSee in der Liste. Fehlt die App dort, kopiere den Link und füge ihn in DubSee ein.
Stelle Deutsch ein, starte das Video und regle die Lautstärke von Original und Übersetzung getrennt.
Wann Hören besser ist als Lesen
Beim Kochen, Reparieren oder Trainieren brauchst du die Augen für das Bild. Mit deutscher Stimme folgst du jedem Schritt, ohne zum Lesen anzuhalten.
Bei einem Vortrag oder langen Interview kannst du das Handy weglegen und einfach zuhören. Der Podcast-Modus passt das Tempo des Videos daran an, wie lange die Übersetzung zum Sprechen braucht.
Kann ich YouTube-Videos kostenlos mit Stimme übersetzen?
Ja, du kannst DubSee kostenlos nutzen. DubSee Pro bietet 10 Stimmen und unbegrenzte Synchronisation. Die Preise stehen in der App.
Geht das nur mit englischen Videos?
Nein. Du kannst auch Videos in anderen Sprachen auf Deutsch hören, zum Beispiel auf Spanisch, Japanisch oder Türkisch.
Höre ich die Stimme der Person im Video?
Nein. DubSee liest die Übersetzung mit einer KI-Stimme vor, die du in der App auswählst. Die Stimme der sprechenden Person wird nicht kopiert.
Funktioniert das mit jedem Video?
Bei der großen Mehrheit der YouTube-Videos, ja. Shorts, Livestreams und Videos, die in anderen Apps gesperrt sind, werden nicht unterstützt. Die seltenen Videos ganz ohne Untertitel lassen sich nicht synchronisieren.""",
 'it': """tradurre-video-youtube-con-voce
Tradurre video YouTube con voce in italiano | DubSee
Come tradurre un video di YouTube con la voce in italiano?
Tre modi per tradurre un video di YouTube e quale ti dà una voce italiana.
Per ascoltare la traduzione invece di leggerla, condividi il video con DubSee su Android o iPhone e scegli italiano. La voce segue le immagini e puoi iniziare gratis.
Tre modi per tradurre un video di YouTube
La traccia audio di YouTube
Alcuni canali offrono il video già doppiato. Apri le impostazioni del player, tocca «Traccia audio» e cerca italiano. Se c’è, non ti serve altro. Se manca, su YouTube quel video non ha una voce italiana.
I sottotitoli tradotti
YouTube può tradurre il testo sullo schermo, ma la voce resta quella originale. Va bene per un’informazione veloce. In un tutorial devi scegliere se leggere o guardare che cosa fanno le mani.
Una voce italiana con DubSee
DubSee traduce il video e legge la traduzione in italiano mentre lo guardi. Segue i riferimenti temporali del video, quindi ogni frase arriva al suo posto. Non registra lo schermo e non usa il microfono.
Come ottenere la voce in italiano
Nell’app di YouTube apri il video e tocca Condividi.
Scegli DubSee nell’elenco. Se non lo vedi, copia il link e incollalo nell’app.
Seleziona italiano, avvia il video e regola separatamente il volume della voce originale e quello della traduzione.
Quando conviene ascoltare invece di leggere
Per una ricetta, una riparazione o un allenamento hai bisogno di guardare le immagini. Con la voce in italiano segui ogni passaggio senza fermare il video per leggere.
Con una conferenza o una lunga intervista puoi posare il telefono e ascoltare. La modalità Podcast adatta la velocità del video al tempo necessario per pronunciare la traduzione.
Posso tradurre gratis un video di YouTube con la voce?
Sì, puoi usare DubSee gratis. DubSee Pro offre 10 voci e doppiaggio illimitato. I prezzi sono indicati nell’app.
Funziona solo con i video in inglese?
No. Puoi ascoltare in italiano anche video in altre lingue, per esempio in spagnolo, giapponese o tedesco.
Sento la voce della persona che parla?
No. DubSee legge la traduzione con una voce di intelligenza artificiale che scegli nell’app. Non copia la voce di chi parla.
Funziona con qualsiasi video?
Funziona con la grande maggioranza dei video di YouTube. Shorts, dirette e video bloccati in altre app non sono supportati, e i rari video del tutto privi di sottotitoli non possono essere doppiati.""",
 'cs': """preklad-videa-youtube-s-hlasem
Překlad videa z YouTube do češtiny s hlasem | DubSee
Jak přeložit video z YouTube do češtiny s hlasem?
Tři způsoby, jak přeložit video z YouTube, a který z nich mluví česky.
Chceš překlad slyšet, a ne číst? Sdílej video do aplikace DubSee na Androidu nebo iPhonu a zvol češtinu. Hlas jde s obrazem a začít můžeš zdarma.
Tři způsoby, jak přeložit video z YouTube
Zvuková stopa na YouTube
Některé kanály přidávají vlastní dabing. Otevři nastavení přehrávače a podívej se, jestli je u zvukové stopy čeština. Automatický dabing z angličtiny do češtiny YouTube zatím nenabízí: k 30. prosinci 2026 čeština v <a rel="external" href="https://support.google.com/youtube/answer/15569972">seznamu jazyků v nápovědě YouTube</a> nebyla.
Přeložené titulky
YouTube umí přeložit text na obrazovce, ale hlas zůstane původní. Na rychlou informaci to stačí. U návodu si musíš vybrat, jestli budeš číst, nebo sledovat ruce v záběru.
Český hlas s DubSee
DubSee video přeloží a překlad čte česky, zatímco se díváš. Řídí se časovými značkami samotného videa, takže každá věta zazní na svém místě. Nenahrává obrazovku a nepoužívá mikrofon.
Jak získat český hlas krok za krokem
V aplikaci YouTube otevři video a klepni na Sdílet.
V seznamu vyber DubSee. Pokud ho tam nevidíš, zkopíruj odkaz a vlož ho do aplikace.
Zvol češtinu, spusť video a nastav zvlášť hlasitost původního zvuku a zvlášť hlasitost překladu.
Kdy je lepší poslouchat než číst
Při vaření, opravě nebo cvičení potřebuješ oči na obraze. S českým hlasem sleduješ každý krok a nemusíš video zastavovat kvůli čtení.
U přednášky nebo dlouhého rozhovoru můžeš telefon odložit a jen poslouchat. Režim Podcast přizpůsobí rychlost videa tomu, jak dlouho trvá překlad vyslovit.
Jde přeložit video z YouTube s hlasem zdarma?
Ano, DubSee můžeš používat zdarma. DubSee Pro nabízí 10 hlasů a neomezený dabing. Ceny najdeš v aplikaci.
Funguje to jen s anglickými videi?
Ne. Česky si můžeš poslechnout i videa v jiných jazycích, například v němčině, španělštině nebo japonštině.
Uslyším hlas člověka z videa?
Ne. DubSee čte překlad hlasem umělé inteligence, který si vybereš v aplikaci. Hlas mluvčího nekopíruje.
Funguje to u každého videa?
Funguje u naprosté většiny videí na YouTube. Shorts, živá vysílání a videa blokovaná v jiných aplikacích nejsou podporována a vzácná videa úplně bez titulků nadabovat nejde.""",
}


def pair():
    group = {}
    for code, block in RAW.items():
        lines = block.split('\n')
        if len(lines) != len(FIELDS):
            raise SystemExit(f'voice page {code}: expected {len(FIELDS)} lines, got {len(lines)}')
        row = dict(zip(FIELDS, lines))
        def e(key):
            # The only markup allowed in RAW is a link to the YouTube help page.
            return row[key] if '<a ' in row[key] else escape(row[key], quote=False)
        ways = ''.join(f'<h3>{e(k + "_t")}</h3><p>{e(k)}</p>' for k in ('w1', 'w2', 'w3'))
        body = (
            f'<h2>{e("ways_h")}</h2>{ways}'
            f'<h2>{e("steps_h")}</h2><ol><li>{e("s1")}</li><li>{e("s2")}</li><li>{e("s3")}</li></ol>'
            f'<h2>{e("use_h")}</h2><p>{e("u1")}</p><p>{e("u2")}</p>'
        )
        group[code] = {k: row[k] for k in ('slug', 'title', 'h1', 'teaser', 'description')} | {
            'body': body, 'faq': [(row[f'q{i}'], row[f'a{i}']) for i in range(1, 5)]}
    return group
