"""Website copy by market. A regional page is not an additional app language."""
from html import escape
from taglines import IN_STEP, TAGLINES

# heading, emphasis, title, introduction, question, answer
LANDING = {
    'de': (
        'YouTube-Videos', 'auf Deutsch hören',
        'YouTube-Videos übersetzen und auf Deutsch hören | DubSee',
        'DubSee übersetzt verfügbare Untertitel und liest sie passend zum Bild vor. So kannst du YouTube-Videos auf Android und iPhone auf Deutsch hören.',
        'Wie kann ich ein YouTube-Video ohne deutsche Tonspur auf Deutsch hören?',
        'Tippe in YouTube auf „Teilen“ und wähle DubSee. Stelle Deutsch ein und starte das Video. Für die deutsche Sprachausgabe braucht DubSee zugängliche Untertitel, etwa auf Englisch. Eine deutsche Tonspur ist dafür nicht nötig.'),
    'es': (
        'Escucha vídeos de YouTube', 'en español',
        'Traducir y doblar vídeos de YouTube al español | DubSee',
        'Con DubSee puedes ver vídeos de YouTube doblados al español en Android y iPhone. La app traduce los subtítulos disponibles y los lee al ritmo del vídeo.',
        '¿Cómo puedo escuchar un vídeo de YouTube si no tiene audio en español?',
        'Pulsa Compartir en YouTube y elige DubSee. También puedes pegar el enlace en la app. Selecciona español y dale al play. Si el vídeo tiene subtítulos accesibles en inglés, por ejemplo, puedes escucharlo en español aunque no incluya esa pista de audio.'),
    'it': (
        'Ascolta i video di YouTube', 'in italiano',
        'Tradurre e doppiare i video di YouTube in italiano | DubSee',
        'DubSee traduce i sottotitoli disponibili e li legge in sincronia con il video. Su Android e iPhone puoi ascoltare in italiano anche una lezione in inglese.',
        'Come ascoltare un video di YouTube se manca la traccia audio in italiano?',
        'Tocca Condividi su YouTube, scegli DubSee e seleziona italiano. Se preferisci, incolla il link nell’app. Avvia il video e abbassa il volume originale per sentire meglio il doppiaggio. Servono sottotitoli accessibili e un video riproducibile nell’app.'),
    'pt-br': (
        'Assista a vídeos do YouTube', 'dublados em português',
        'Traduzir e dublar vídeos do YouTube no celular | DubSee',
        'O DubSee traduz as legendas disponíveis e lê a tradução no ritmo do vídeo. Ouça aulas, entrevistas e tutoriais do YouTube em português no Android ou iPhone.',
        'Como assistir a um vídeo do YouTube em português se ele só tem áudio em inglês?',
        'No YouTube, toque em Compartilhar e escolha o DubSee. Se preferir, copie o link e cole no app. Selecione português e dê o play. O DubSee usa as legendas disponíveis, que podem estar em inglês, para gerar a dublagem enquanto você assiste.'),
    'pt': (
        'Ouve vídeos do YouTube', 'em português',
        'Traduzir vídeos do YouTube com dobragem em português | DubSee',
        'O DubSee traduz as legendas disponíveis e lê o texto em voz alta, a acompanhar o vídeo. Ouve o YouTube em português no teu telemóvel Android ou iPhone.',
        'Como ouvir um vídeo do YouTube sem faixa de áudio em português?',
        'Toca em Partilhar no YouTube e escolhe o DubSee ou cola a ligação na aplicação. Seleciona português e inicia a reprodução. Se a aplicação conseguir aceder às legendas e reproduzir o vídeo, podes ouvir a tradução enquanto vês as imagens.'),
    'fr': (
        'Écoutez les vidéos YouTube', 'en français',
        'Traduire et doubler une vidéo YouTube en français | DubSee',
        'Avec DubSee sur Android et iPhone, écoutez une vidéo YouTube en français. L’application traduit les sous-titres disponibles et les lit au rythme des images.',
        'Comment écouter une vidéo YouTube sans piste audio en français ?',
        'Dans YouTube, appuyez sur Partager et choisissez DubSee. Sélectionnez le français, puis lancez la lecture. Des sous-titres accessibles, par exemple en anglais, suffisent si la vidéo peut être lue dans l’application.'),
    'nl': (
        'Luister naar YouTube-video’s', 'in het Nederlands',
        'YouTube-video’s vertalen en in het Nederlands beluisteren | DubSee',
        'DubSee vertaalt de beschikbare ondertiteling en leest die op het juiste moment voor. Zo luister je op Android en iPhone naar YouTube in het Nederlands.',
        'Hoe beluister ik een YouTube-video zonder Nederlands audiospoor?',
        'Tik in YouTube op Delen en kies DubSee of plak de link in de app. Kies Nederlands en start de video. De app heeft toegang tot de ondertiteling nodig en moet de video kunnen afspelen.'),
    'pl': (
        'Oglądaj filmy z YouTube', 'z polskim lektorem',
        'Jak tłumaczyć filmy z YouTube na polski z lektorem | DubSee',
        'DubSee tłumaczy dostępne napisy i odczytuje je zgodnie z rytmem filmu. Słuchaj filmów z YouTube po polsku na telefonie z Androidem lub na iPhonie.',
        'Jak obejrzeć film z YouTube po polsku, gdy brakuje polskiej ścieżki dźwiękowej?',
        'W YouTube wybierz Udostępnij, a następnie DubSee. Możesz też wkleić link w aplikacji. Wybierz język polski i włącz film. Aplikacja musi mieć dostęp do napisów i możliwość odtworzenia filmu.'),
}

EUROPE = {
    'sv': ('Översätt YouTube-videor och lyssna på svenska', 'på svenska'),
    'da': ('Oversæt YouTube-videoer og lyt på dansk', 'på dansk'),
    'fi': ('Käännä YouTube-videoita ja kuuntele suomeksi', 'suomeksi'),
    'el': ('Μετάφραση και μεταγλώττιση βίντεο YouTube στα ελληνικά', 'στα ελληνικά'),
    'cs': ('Překlad a dabing videí z YouTube do češtiny', 'v češtině'),
    'sk': ('Preklad a dabing videí z YouTube do slovenčiny', 'v slovenčine'),
    'sl': ('Prevod in sinhronizacija videov z YouTuba v slovenščino', 'v slovenščini'),
    'hr': ('Prijevod i sinkronizacija YouTube videozapisa na hrvatski', 'na hrvatskom'),
    'hu': ('YouTube-videók fordítása és magyar szinkron', 'magyarul'),
    'ro': ('Traducere și dublaj în română pentru videoclipuri YouTube', 'în română'),
    'bg': ('Превод и дублаж на видеоклипове от YouTube на български', 'на български'),
    'et': ('YouTube’i videote tõlkimine ja eestikeelne pealelugemine', 'eesti keeles'),
    'lv': ('YouTube video tulkošana un ierunāšana latviešu valodā', 'latviešu valodā'),
    'lt': ('YouTube vaizdo įrašų vertimas ir įgarsinimas lietuviškai', 'lietuviškai'),
    'ru': ('Перевод видео с YouTube и озвучка на русском', 'на русском языке'),
    'uk': ('Переклад відео з YouTube та озвучення українською', 'українською'),
}


STORES_BY_MARKET = {
    'de': ('de','de','Deutschland'), 'es': ('es','es','España'),
    'it': ('it','it','Italia'), 'pt-br': ('br','pt-BR','Brasil'),
    'pt': ('pt','pt-PT','Portugal'), 'fr': ('fr','fr','France'),
    'nl': ('nl','nl','Nederland'), 'pl': ('pl','pl','Polska'),
    # The App Store opens in English in these countries unless the language is named.
    'cs': ('cz','cs','Česko'), 'sk': ('sk','sk','Slovensko'),
    'ro': ('ro','ro','România'), 'hu': ('hu','hu','Magyarország'),
    'el': ('gr','el','Ελλάδα'), 'da': ('dk','da','Danmark'),
    'fi': ('fi','fi','Suomi'), 'sv': ('se','sv','Sverige'),
    'hr': ('hr','hr','Hrvatska'), 'uk': ('ua','uk','Україна'),
    'hi': ('in','hi','भारत'), 'id': ('id','id','Indonesia'),
    'vi': ('vn','vi','Việt Nam'), 'ar': ('sa','ar','السعودية'),
}


def store_nav(code, apple, play):
    if code not in STORES_BY_MARKET:
        return ''
    country, language, label = STORES_BY_MARKET[code]
    apple = apple.replace('/app/', f'/{country}/app/') + '?l=' + language
    play += '&hl=' + language + '&gl=' + country.upper()
    return (f'<a rel="external" href="{escape(apple)}">App Store · {label}</a>'
            f'<a rel="external" href="{escape(play)}">Google Play · {label}</a>')


def localize(locales, extras, facts, search, about, questions):
    locales['pt']['native'] = 'Português (Portugal)'
    locales['pt-br'] = locales['pt'] | dict(
        native='Português (Brasil)', features='Recursos', faq='Perguntas frequentes',
        languages='Idiomas', voices='Vozes',
        privacy='Privacidade', terms='Termos de uso', support='Suporte',
        disclaimer='O DubSee é um aplicativo independente, sem vínculo, patrocínio ou aprovação do YouTube ou do Google. YouTube é uma marca do Google LLC.')
    extras['pt-br'] = extras['pt'].copy()
    TAGLINES['pt-br'] = 'Dublagem de vídeo que acompanha a imagem'
    IN_STEP['pt-br'] = 'Dublagem que acompanha a imagem'
    facts['pt-br'] = facts['pt'] | dict(
        unlimited='Dublagem com IA', adfree='DubSee Pro',
        hero_alt='Vídeo do YouTube com dublagem e legendas traduzidas no DubSee para iPhone',
        step1='Compartilhe o vídeo', step1body='No YouTube, toque em Compartilhar e escolha o DubSee. Você também pode copiar o link e colar no app.',
        step2='Escolha o idioma', step2body='Selecione português ou outro idioma disponível. Escolha a voz que você quer ouvir.',
        step3='Dê o play', step3body='Ajuste o volume da dublagem e o do vídeo original separadamente.',
        life='Aprenda no seu ritmo', study='Acompanhe a aula', studybody='Ouça a explicação em português enquanto acompanha as fórmulas e os desenhos na tela.',
        craft='Coloque a mão na massa', craftbody='Siga as instruções de um tutorial de marcenaria sem ter que ler cada legenda.',
        background='Ouça com a tela bloqueada', backgroundbody='Com o DubSee Pro, você pode continuar ouvindo a dublagem em segundo plano.',
        boost='Ajuste os dois volumes', boostbody='Diminua o áudio original para ouvir a dublagem com mais clareza ou mantenha as duas vozes para estudar idiomas.',
        library='Salve seus vídeos', librarybody='Organize os favoritos em playlists e retome a reprodução de onde parou.',
        gallery='Conheça o DubSee', compatible='Quais vídeos funcionam no DubSee?',
        compatiblebody='O vídeo precisa ter legendas acessíveis e permitir a reprodução no app. Shorts e transmissões ao vivo não são compatíveis. Restrições regionais também podem impedir a reprodução.',
        free='Posso testar o DubSee de graça?',
        freebody='O uso gratuito é limitado e pode incluir anúncios com recompensa. O DubSee Pro oferece dublagem ilimitada, sem anúncios, dez vozes e reprodução em segundo plano. Consulte os preços no app antes de assinar.',
        finish='O que você quer assistir em português?')
    facts['pt'].update(step1='Partilha o vídeo', step1body='No YouTube, toca em Partilhar e escolhe o DubSee.', step2='Escolhe a língua',
        step2body='Seleciona a língua e a voz que queres ouvir.', step3='Inicia a reprodução', step3body='Ajusta o volume da dobragem e o do vídeo original em separado.',
        boostbody='Baixa o volume do vídeo original para ouvires melhor a tradução.', librarybody='Guarda os teus favoritos em listas e retoma o vídeo onde ficaste.',
        freebody='A utilização gratuita tem limites e pode incluir anúncios com recompensa. O DubSee Pro permite ouvir a dobragem sem limites nem anúncios, mesmo com o ecrã bloqueado. Consulta os preços na aplicação.')
    about['pt-br'] = dict(q='Para que serve o app DubSee?', a='O DubSee é um aplicativo de tradução e dublagem de vídeos do YouTube para Android e iPhone. Ele usa os tempos das legendas para ler a tradução em um dos 31 idiomas disponíveis.')
    about['pt'] = dict(q='O que é a aplicação DubSee?', a='O DubSee é uma aplicação de tradução e dobragem para Android e iPhone. Traduz as legendas disponíveis nos vídeos do YouTube e lê a tradução em 31 línguas, respeitando os tempos das legendas.')
    questions['pt-br'] = [
        dict(q='Preciso baixar o vídeo para ouvir a dublagem?', a='Não. Compartilhe o link com o DubSee e assista no app. A dublagem é reproduzida enquanto você assiste.'),
        dict(q='Posso acompanhar as legendas nos dois idiomas?', a='Sim. Você pode acompanhar a legenda original junto com a tradução e controlar separadamente o volume de cada áudio.')]
    for code, (phrase, emphasis) in EUROPE.items():
        facts[code]['accent'] = emphasis
        search[code]['title'] = phrase + ' | DubSee'
    for code, (first, accent, title, lead, question, answer) in LANDING.items():
        facts[code].update(title=first, accent=accent, lead=lead)
        search[code]=dict(title=title, description=lead, heading=question, question=question, answer=answer)
