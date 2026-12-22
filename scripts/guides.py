"""Localized how-to guides. Keep published slugs stable across updates."""
import json
from html import escape
from pathlib import Path
from taglines import TAGLINES
from listening import LABELS, entries

PAIRS = [
    {
        'en': {
            'slug': 'how-to-translate-youtube-videos-on-android',
            'title': 'How to Translate YouTube Videos on Android | DubSee',
            'h1': 'How to dub a YouTube video on Android',
            'teaser': 'Share a link, adjust the audio and try Podcast mode.',
            'description': 'On Android, share a captioned YouTube video with DubSee, choose a language and press play. You can listen without screen sharing or microphone recording.',
            'body': """
<h2>From YouTube to spoken translation</h2>
<ol><li>Install DubSee from Google Play on a phone running Android 7.0 or later.</li>
<li>In YouTube, open a regular video and check that captions are available. Tap <strong>Share</strong> and select <strong>DubSee</strong>. If the app is missing from the list, tap <strong>Copy link</strong> and paste it into DubSee.</li>
<li>Choose the language you want to hear and a voice. Open the player and press play. DubSee generates the voice on your phone using the translated captions.</li></ol>
<h2>Choose the right playback settings</h2>
<p>For a repair tutorial, keep the video at its usual speed. Turn down the original audio in player settings until you can hear the instructions clearly. Turn on both subtitle tracks to check a technical term against the original.</p>
<p>For a long interview, try <strong>Podcast mode</strong>. The player can slow down or speed up the video to match the time it takes to say the translation. Turn the mode off when you want to return to normal playback.</p>
<h2>If the video plays without a voice</h2>
<p>Make sure dubbed audio is enabled. Check your media volume and the selected language, then try a different captioned video. If that works, the first video may restrict access to captions or playback outside YouTube.</p>""",
            'faq': [
                ('Does DubSee record the sound coming from my phone?', 'No. For dubbing, DubSee follows the caption track. You do not need to start a screen recording or enable the microphone.'),
                ('Can I dub a video for free each day?', 'After the introductory videos, eligible free users can open one new video per day by watching rewarded ads. Replays are available while the video remains in your history.'),
            ],
        },
        'tr': {
            'slug': 'android-youtube-video-cevirisi',
            'title': 'Android’de YouTube Türkçe Dublaj Nasıl Yapılır? | DubSee',
            'h1': 'Android’de YouTube videosu Türkçe dublajla nasıl izlenir?',
            'teaser': 'Bağlantı paylaşmayı, ses ayarlarını ve Podcast modunu öğren.',
            'description': 'Android’de altyazılı bir YouTube videosunu DubSee ile paylaş, Türkçeyi seç ve oynat. Ekran paylaşmadan veya mikrofon kaydı yapmadan dinleyebilirsin.',
            'body': """
<h2>YouTube’dan DubSee’ye geçiş</h2>
<ol><li>Android 7.0 veya üzeri bir telefona Google Play’den DubSee’yi indir.</li>
<li>YouTube’da standart bir video aç ve altyazısının bulunduğunu kontrol et. <strong>Paylaş</strong> menüsünden <strong>DubSee</strong>’yi seç. Listede göremiyorsan <strong>Bağlantıyı kopyala</strong> seçeneğine dokun ve bağlantıyı DubSee’ye yapıştır.</li>
<li>Dublaj dili olarak Türkçeyi seç, dinlemek istediğin sesi ayarla ve oynatıcıyı aç. DubSee çevrilen altyazıyı telefonunda seslendirir.</li></ol>
<h2>Ders ile röportaj için farklı ayarlar</h2>
<p>Bir tamir videosunda el hareketlerini takip ediyorsan videoyu normal hızında bırak. Oynatıcı ayarlarında orijinal sesi kısarak Türkçe anlatımı öne çıkar. Teknik bir terimi kontrol etmek için video altyazısıyla Türkçe altyazıyı birlikte açabilirsin.</p>
<p>Uzun bir röportajda <strong>Podcast modu</strong>nu dene. Bu mod, çeviriyi okumak için gereken süreye göre videoyu hızlandırır veya yavaşlatır. Normal oynatmaya dönmek için modu kapatabilirsin.</p>
<h2>Video açılıyor ama dublaj duyulmuyorsa</h2>
<p>Dublaj sesinin açık olduğundan emin ol. Telefonun medya sesini ve seçtiğin dili kontrol et. Altyazısı olan başka bir videoda ses geliyorsa ilk videonun altyazısına erişim veya uygulama içinde oynatma kısıtlanmış olabilir.</p>""",
            'faq': [
                ('DubSee telefonumun sesini kaydeder mi?', 'Hayır. DubSee dublaj için altyazıları kullanır. Ekran kaydı başlatman veya mikrofonu açman gerekmez.'),
                ('Her gün ücretsiz dublaj yapabilir miyim?', 'İlk ücretsiz videolardan sonra uygun kullanıcılar ödüllü reklam izleyerek günde bir yeni video açabilir. Bir video geçmişinde kaldığı sürece onu tekrar izleyebilirsin.'),
            ],
        },
    },
    {
        'en': {
            'slug': 'how-to-translate-youtube-videos-on-iphone',
            'title': 'How to Translate YouTube Videos on iPhone | DubSee',
            'h1': 'How to translate YouTube videos on iPhone',
            'teaser': 'Find DubSee in the share sheet and compare two subtitle tracks.',
            'description': 'Send a video from the iPhone share sheet to DubSee. Listen to an AI voice and follow the original captions alongside their translation.',
            'body': """
<h2>Share from the YouTube app</h2>
<ol><li>Get DubSee from the App Store on an iPhone running iOS 16.4 or later.</li>
<li>Open a captioned video in YouTube. Tap <strong>Share</strong>. If you see a short list of apps, tap <strong>More</strong> to open the iOS share sheet and look for DubSee.</li>
<li>Alternatively, tap <strong>Copy link</strong>, open DubSee and paste the link. Select your dubbing language and voice, then start playback.</li></ol>
<h2>Compare the original with the translation</h2>
<p>For a language lesson, enable both subtitle tracks in player settings. Listen to the original speaker with the dub turned down, then replay a sentence with the dubbed voice louder. For a cooking demonstration, turn the original audio down so you can follow the instructions while watching the technique.</p>
<h2>Return to a video</h2>
<p>Save a lesson to a playlist in your library and resume it later. DubSee Pro also lets you listen in the background with the screen locked. If you cannot hear the dub, check the selected voice and try another video with accessible captions.</p>""",
            'faq': [
                ('What if DubSee is missing from the iPhone share sheet?', 'Copy the YouTube link, open DubSee and paste the link directly into the app.'),
                ('Do I need a translated subtitle track on YouTube?', 'The source captions are enough for a supported video. DubSee translates them into the language you select.'),
            ],
        },
        'tr': {
            'slug': 'iphone-youtube-video-cevirisi',
            'title': 'iPhone’da YouTube Videosu Nasıl Türkçeye Çevrilir? | DubSee',
            'h1': 'iPhone’da YouTube videosu nasıl Türkçeye çevrilir?',
            'teaser': 'iPhone paylaşım menüsünü ve çift altyazıyı kullan.',
            'description': 'iPhone’daki paylaşım menüsünden videoyu DubSee’ye gönder. Türkçe dublajı dinlerken orijinal altyazıyı ve çeviriyi aynı anda takip et.',
            'body': """
<h2>YouTube uygulamasından paylaş</h2>
<ol><li>iOS 16.4 veya üzeri bir iPhone’a App Store’dan DubSee’yi indir.</li>
<li>YouTube’da altyazısı olan bir video açıp <strong>Paylaş</strong>’a dokun. Kısa bir uygulama listesi görüyorsan <strong>Diğer</strong> seçeneğiyle iOS paylaşım menüsünü aç ve DubSee’yi seç.</li>
<li>İstersen <strong>Bağlantıyı kopyala</strong> seçeneğini kullanıp bağlantıyı doğrudan DubSee’ye yapıştır. Dublaj dili olarak Türkçeyi ve dinlemek istediğin sesi seç, ardından oynat.</li></ol>
<h2>İngilizce altyazıyla Türkçe çeviriyi karşılaştır</h2>
<p>Dil çalışıyorsan oynatıcı ayarlarında her iki altyazıyı aç. Dublajı kısarak önce orijinal konuşmayı dinle. Aynı cümleye geri dönüp Türkçe sesi yükselt. Bir yemek tarifi izliyorsan orijinal sesi kısarak dikkatin dağılmadan aşçının el hareketlerini takip edebilirsin.</p>
<h2>Videoya sonra devam et</h2>
<p>Dersi kütüphanende bir listeye kaydet ve sonra kaldığın yerden aç. DubSee Pro ile ekran kilitliyken de dinleyebilirsin. Dublaj duyulmuyorsa seçili sesi kontrol et ve altyazısı bulunan başka bir video dene.</p>""",
            'faq': [
                ('DubSee iPhone paylaşım menüsünde görünmüyorsa ne yapabilirim?', 'YouTube bağlantısını kopyala, DubSee’yi aç ve bağlantıyı doğrudan uygulamaya yapıştır.'),
                ('Videoda Türkçe altyazı bulunması şart mı?', 'Desteklenen bir videoda orijinal dilde erişilebilir altyazı yeterlidir. DubSee bu altyazıyı Türkçeye çevirir.'),
            ],
        },
    },
    {
        'en': {
            'slug': 'youtube-video-translator',
            'title': 'How to Watch YouTube Without a Dubbed Audio Track | DubSee',
            'h1': 'Can I translate a YouTube video without an English audio track?',
            'teaser': 'Check captions and see which videos you can translate.',
            'description': 'If YouTube does not offer audio in your language, check for captions. DubSee can translate accessible captions and read them aloud on Android and iPhone.',
            'body': """
<h2>Check the audio and captions first</h2>
<p>Open the settings on the YouTube player. If the audio track menu already includes your preferred language, select it there. If it is missing, look for captions in the language of the speaker.</p>
<p>For example, a Spanish lecture with Spanish captions can work even when there is no English audio track. Share its link with DubSee and choose English. The app uses the Spanish captions to time the English voice.</p>
<h2>Which links work?</h2>
<ul><li><strong>Regular videos with accessible captions</strong> can play with spoken translation, including tutorials, documentaries and recorded interviews.</li>
<li><strong>Words burned into the picture</strong> are not a caption track. If there are no accessible captions, DubSee cannot generate the dub.</li>
<li><strong>Shorts and live streams</strong> are unsupported. Regional restrictions or disabled embedded playback may also prevent a video from opening.</li></ul>
<h2>Which languages can I listen in?</h2>
<p>DubSee supports 31 dubbing languages. The available choices are @@LANGS@@.</p>""",
            'faq': [
                ('Can I listen to a Japanese tutorial in English?', 'Yes, if the video has accessible captions and allows embedded playback. Pick English as the dubbing language in DubSee.'),
                ('Why is a name or number translated incorrectly?', 'The translation uses the source captions. Compare the original and translated subtitles to check the wording, especially with automatically generated captions.'),
            ],
        },
        'tr': {
            'slug': 'youtube-videolarini-turkce-dinleme',
            'title': 'Türkçe Ses Seçeneği Olmayan YouTube Videolarını Dinle | DubSee',
            'h1': 'Türkçe ses seçeneği olmayan YouTube videosunu nasıl dinlerim?',
            'teaser': 'Hazır Türkçe ses yoksa hangi videoların çevrilebildiğine bak.',
            'description': 'YouTube’da Türkçe ses parçası görünmüyorsa altyazıyı kontrol et. DubSee, erişilebilir altyazısı olan videoları Android ve iPhone’da Türkçe seslendirebilir.',
            'body': """
<h2>Önce ses parçasını ve altyazıyı kontrol et</h2>
<p>YouTube oynatıcısının ayarlarını aç. Ses parçası menüsünde Türkçe varsa doğrudan seçebilirsin. Yoksa videoda konuşulan dilde altyazı olup olmadığına bak.</p>
<p>Örneğin, İngilizce anlatılan bir yazılım dersinde yalnızca İngilizce altyazı olabilir. Bağlantıyı DubSee ile paylaş ve Türkçeyi seç. Uygulama, Türkçe seslendirmeyi İngilizce altyazının zamanlamasına göre oynatır.</p>
<h2>Hangi bağlantılar çalışır?</h2>
<ul><li><strong>Erişilebilir altyazısı olan standart videolarda</strong> dersleri, belgeselleri ve kaydedilmiş röportajları Türkçe dinleyebilirsin.</li>
<li><strong>Görüntünün içine yazılmış metinler</strong> tek başına yeterli olmaz. DubSee’nin okuyabileceği bir altyazı parçası gerekir.</li>
<li><strong>Shorts ve canlı yayınlar</strong> desteklenmez. Bölge kısıtlaması veya uygulama içinde oynatma izninin kapalı olması da videonun açılmasını engelleyebilir.</li></ul>
<h2>Türkçe dışında hangi dilleri seçebilirim?</h2>
<p>DubSee’nin desteklediği 31 dublaj dili kendi adlarıyla aşağıda listeleniyor.</p><p>@@LANGS@@</p>""",
            'faq': [
                ('Almanca bir belgeseli Türkçe dinleyebilir miyim?', 'Evet. Belgeselin erişilebilir altyazısı varsa ve uygulama içinde oynatılabiliyorsa DubSee’de dublaj dilini Türkçe seçebilirsin.'),
                ('Çeviride bir isim veya sayı neden yanlış okunuyor?', 'Çeviri kaynak altyazıya dayanır. Özellikle otomatik oluşturulan altyazılarda bir hata varsa orijinal metni ve çeviriyi birlikte açıp karşılaştırabilirsin.'),
            ],
        },
    },
    {
        'en': {
            'slug': 'ai-video-dubbing',
            'title': 'How AI Dubbing Follows YouTube Captions | DubSee',
            'h1': 'How AI dubbing follows the video',
            'teaser': 'See how subtitle timing and on-device speech work together.',
            'description': 'DubSee translates timed captions and reads them with an AI voice while you watch. Learn how this works without sharing your screen or recording audio.',
            'body': """
<h2>From a caption to a voice</h2>
<p>Each caption has words and a time range. When a cooking instructor says “reduce the heat,” the caption marks where that instruction belongs. DubSee translates the words and uses the timestamp to play the new voice near the same moment in the recipe.</p>
<p>A translated sentence can take longer to say. On Android, Podcast mode adjusts the playback speed to give the narration room. For precise instructions, keep the original captions visible so you can double-check details.</p>
<h2>What happens on the phone?</h2>
<p>DubSee generates the spoken voice on the device. It does not need a microphone recording, screen sharing or a downloaded video file. Watching the video and retrieving the captions still require an internet connection.</p>
<h2>What does Pro include?</h2>
<p>DubSee Pro offers unlimited ad-free dubbing for supported videos, ten voice options and background listening. Your app shows local prices and plan details before purchase. The same caption and playback requirements apply to free and Pro users.</p>""",
            'faq': [
                ('Does DubSee clone the speaker’s voice?', 'You choose a synthetic voice for the translated captions. It does not reproduce the original speaker’s voice.'),
                ('Can I export a dubbed video file?', 'DubSee plays the dub while you watch. A saved playlist holds links to videos for later playback. It does not export a translated MP4.'),
            ],
        },
        'tr': {
            'slug': 'yapay-zeka-video-dublaji',
            'title': 'YouTube için Yapay Zekâ Dublajı Nasıl Çalışır? | DubSee',
            'h1': 'Yapay zekâ dublajı görüntüyü nasıl takip eder?',
            'teaser': 'Altyazı zamanlamasının ve telefonda seslendirmenin nasıl çalıştığını gör.',
            'description': 'DubSee zaman kodlu altyazıları çevirir ve videoyu izlerken yapay zekâ sesiyle okur. Dublaj için ekran paylaşımı veya ses kaydı gerekmez.',
            'body': """
<h2>Bir altyazı satırından Türkçe sese</h2>
<p>Her altyazı satırında bir metin ve zaman aralığı bulunur. Örneğin bir yemek videosunda aşçının “reduce the heat” dediği anı İngilizce altyazı işaretler. DubSee bu ifadeyi “ateşi kıs” diye çevirip tarifte aynı adıma gelindiğinde seslendirir.</p>
<p>Çeviri bazen orijinal cümleden uzun sürer. Android’de Podcast modu, anlatıma zaman tanımak için videonun hızını ayarlayabilir. Ölçü gibi ayrıntıları kontrol etmek istersen orijinal altyazıyı da açık tutabilirsin.</p>
<h2>Telefonumda hangi işlemler yapılır?</h2>
<p>DubSee yapay zekâ sesini cihazında üretir. Mikrofon kaydı yapman, ekranını paylaşman veya videoyu indirmen gerekmez. Videoyu oynatmak ve altyazılara erişmek için internet bağlantısı gerekir.</p>
<h2>Pro hangi özellikleri sunar?</h2>
<p>DubSee Pro desteklenen videolarda sınırsız ve reklamsız dublaj, 10 ses seçeneği ve arka planda dinleme sunar. Güncel fiyatları ve plan ayrıntılarını satın almadan önce uygulamada görebilirsin. Altyazı ve oynatma gereksinimleri ücretsiz kullanımda ve Pro’da aynıdır.</p>""",
            'faq': [
                ('DubSee konuşmacının sesini klonlar mı?', 'Çevrilen altyazı, uygulamada seçtiğin yapay zekâ sesiyle okunur. Konuşmacının sesi kopyalanmaz.'),
                ('Türkçe dublajlı video dosyası indirebilir miyim?', 'DubSee dublajı izlerken oynatır. Kütüphaneye kaydettiğin bağlantıları daha sonra tekrar açabilirsin. Dublajlı MP4 dosyası oluşturulmaz.'),
            ],
        },
    },
]


listening = next(group for group in PAIRS if group['en']['slug']=='youtube-video-translator')
listening.update(entries())


def home_guide_section(code):
    if not any(code in group for group in PAIRS):
        return ''
    heading = 'YouTube dubbing guides' if code == 'en' else 'YouTube dublaj rehberleri'
    if code in LABELS:
        heading = LABELS[code][0]
    items = ''.join(
        f'<a href="{entry["slug"]}/"><strong>{escape(entry["h1"])}</strong><span>{escape(entry["teaser"])}</span></a>'
        for entry in (pair[code] for pair in PAIRS if code in pair)
    )
    return (
        f'<section class="section wrap" id="guides"><h2 class="section-heading">{heading}</h2>'
        f'<div class="guide-links">{items}</div></section>'
    )


def guide_urls(base):
    found = []
    for pair in PAIRS:
        found.append({code: address(base, code, row) for code, row in pair.items()})
    return found


def address(base, code, row):
    folder = '' if code == 'en' else code + '/'
    return f"{base}/{folder}{row['slug']}/"


def alternates(group):
    return {('pt-BR' if code == 'pt-br' else code): href for code, href in group.items()} | {'x-default': group['en']}


def _href(lang, target, pair):
    root = '../' if lang == 'en' else '../../'
    if target == lang:
        return './'
    if target == 'en':
        return root + pair['en']['slug'] + '/'
    if target in pair:
        return root + target + '/' + pair[target]['slug'] + '/'
    return root + target + '/'


def _page(lang, pair, locales, base, application, email, icons, year, lang_list):
    meta = pair[lang]
    other = 'tr' if lang == 'en' else 'en'
    prefix = '../' if lang == 'en' else '../../'
    home = '../'
    group = {code: address(base, code, row) for code, row in pair.items()}
    canonical = group[lang]
    tag = 'pt-BR' if lang == 'pt-br' else lang
    links = '\n'.join(f'<link rel="alternate" hreflang="{c}" href="{v}">' for c,v in alternates(group).items())
    other_url = _href(lang, other, pair)
    title = meta['title']
    description = meta['description']
    faqs = [{'q': q, 'a': a} for q, a in meta['faq']]
    related = ''.join(
        f'<a href="../{entry[lang]["slug"]}/">{escape(entry[lang]["h1"])}</a>'
        for entry in PAIRS if entry != pair and lang in entry
    )
    faq_html = ''.join(
        f'<details class="faq-item"><summary>{escape(item["q"])}</summary><p>{escape(item["a"])}</p></details>'
        for item in faqs
    )
    current_page = ' aria-current="page"'
    options = ''.join(
        f'<a class="language-option" data-code="{code}" lang="{code}" hreflang="{code}" href="{_href(lang, code, pair)}"'
        f'{current_page if code == lang else ""}>{escape(row["native"])}</a>'
        for code, row in locales.items()
    )
    crumbs_home = 'Home' if lang == 'en' else 'Ana sayfa'
    if lang in LABELS:
        crumbs_home = LABELS[lang][1]
    schema = {
        '@context': 'https://schema.org',
        '@graph': [
            {'@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': crumbs_home, 'item': base + ('/' if lang == 'en' else f'/{lang}/')},
                {'@type': 'ListItem', 'position': 2, 'name': meta['h1'], 'item': canonical},
            ]},
            {'@type': 'WebPage', '@id': canonical + '#webpage', 'url': canonical, 'name': title, 'description': description, 'inLanguage': tag, 'isPartOf': {'@id': 'https://burakkyy.github.io/#website'}, 'about': {'@id': application['@id']}},
            {'@type': 'FAQPage', 'inLanguage': tag, 'mainEntity': [
                {'@type': 'Question', 'name': item['q'], 'acceptedAnswer': {'@type': 'Answer', 'text': item['a']}} for item in faqs
            ]},
            application,
        ],
    }
    body = meta['body'].replace('@@LANGS@@', escape(lang_list))
    nav_how = escape('How it works' if lang == 'en' else 'Nasıl çalışır?')
    nav_features = escape('Features' if lang == 'en' else 'Özellikler')
    nav_faq = escape('Questions' if lang == 'en' else 'Sorular')
    privacy = escape('Privacy' if lang == 'en' else 'Gizlilik')
    terms = escape('Terms' if lang == 'en' else 'Kullanım şartları')
    support = escape('Support' if lang == 'en' else 'Destek')
    questions = 'Questions' if lang == 'en' else 'Sorular'
    more = 'Related guides' if lang == 'en' else 'İlgili rehberler'
    locale = 'tr_TR' if lang == 'tr' else 'en_US'
    if lang in LABELS:
        _, _, questions, more, _, locale = LABELS[lang]
        row = locales[lang]
        nav_how, nav_features, nav_faq, privacy, terms, support = (escape(row[k]) for k in ('how','features','faq','privacy','terms','support'))
        related = f'<a href="../#how">{nav_how}</a><a href="../#features">{nav_features}</a><a href="../#faq">{nav_faq}</a>'
    disclaimer = escape(locales[lang]['disclaimer'])
    schema_json = json.dumps(schema, ensure_ascii=False).replace('<', '\\u003c')
    return f'''<!doctype html>
<html lang="{tag}" dir="ltr">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(title)}</title><meta name="description" content="{escape(description, quote=True)}">
<meta name="theme-color" content="#ffffff"><meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{canonical}">
{links}
<link rel="icon" href="{prefix}assets/app-icon.png" type="image/png"><link rel="apple-touch-icon" href="{prefix}assets/app-icon.png">
<meta property="og:type" content="article"><meta property="og:site_name" content="DUBSEE"><meta property="og:locale" content="{locale}"><meta property="og:title" content="{escape(title, quote=True)}"><meta property="og:description" content="{escape(description, quote=True)}"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{base}/assets/og.jpg">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{escape(title, quote=True)}"><meta name="twitter:description" content="{escape(description, quote=True)}"><meta name="twitter:image" content="{base}/assets/og.jpg">
<link rel="stylesheet" href="{prefix}assets/site.css"><link rel="stylesheet" href="{prefix}assets/mobile-refinement.css"><script src="{prefix}assets/site.js" defer></script>
<script type="application/ld+json">{schema_json}</script>
</head>
<body>
<a class="skip" href="#main">{nav_how}</a>
<div class="header-shell"><header class="site-header wrap"><a class="brand" href="{home}" aria-label="DUBSEE"><img src="{prefix}assets/app-icon.png" width="37" height="37" alt=""><span class="brand-copy"><strong>DUBSEE</strong><small>{escape(TAGLINES[lang])}</small></span></a>
<nav class="main-nav" id="main-nav" aria-label="DUBSEE"><a href="{home}#how">{nav_how}</a><a href="{home}#features">{nav_features}</a><a href="{home}#faq">{nav_faq}</a></nav>
<div class="header-actions">{icons['shortcuts']}
<details class="language-picker"><summary aria-label="{escape(locales[lang]['languages'])}">{icons['globe']}<span>{'BR' if lang=='pt-br' else lang.upper()}</span></summary><div class="language-panel"><input type="search" data-language-search placeholder="{escape(locales[lang]['languages'], quote=True)}" aria-label="{escape(locales[lang]['languages'], quote=True)}" autocomplete="off"><nav class="language-list" aria-label="{escape(locales[lang]['languages'], quote=True)}">{options}</nav></div></details>
<details class="mobile-menu"><summary aria-label="{nav_how}">{icons['menu']}</summary><nav aria-label="DUBSEE"><a href="{home}#how">{nav_how}</a><a href="{home}#features">{nav_features}</a><a href="{home}#faq">{nav_faq}</a><a href="../privacy.html">{privacy}</a><a href="../terms.html">{terms}</a><a href="../support.html">{support}</a></nav></details></div></header></div>
<main id="main" class="legal-page guide-page wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="{home}">{crumbs_home}</a><span aria-hidden="true">/</span><span>{escape(meta['h1'])}</span></nav>
<p class="eyebrow">DUBSEE</p>
<h1 class="section-heading">{escape(meta['h1'])}</h1>
<p class="section-sub">{escape(description)}</p>
<p class="section-sub"><a class="text-link" lang="{other}" href="{other_url}">{'Türkçe' if lang == 'en' else 'English'}</a></p>
<article class="legal-copy">{body}<h2>{questions}</h2><div class="faq-list">{faq_html}</div>
{icons['stores']}
<h2>{more}</h2><nav class="related">{related}</nav>
<p><a href="mailto:{escape(email)}">{escape(email)}</a></p>
</article>
</main>
<footer class="site-footer"><div class="wrap"><div class="footer-top"><a class="brand" href="{home}" aria-label="DUBSEE"><img src="{prefix}assets/app-icon.png" width="37" height="37" alt=""><span class="brand-copy"><strong>DUBSEE</strong></span></a><nav class="footer-links" aria-label="{support}"><a href="../privacy.html">{privacy}</a><a href="../terms.html">{terms}</a><a href="../support.html">{support}</a></nav></div><div class="footer-bottom"><p>{disclaimer}</p><span class="copyright">© {year} DUBSEE</span></div></div></footer>
</body></html>'''


def write_guides(root, locales, base, application, email, icons, year):
    root = Path(root)
    lang_list = ', '.join('Português' if c == 'pt' else locales[c]['native'] for c in application['inLanguage'])
    for pair in PAIRS:
        for lang in pair:
            folder = root / pair[lang]['slug'] if lang == 'en' else root / lang / pair[lang]['slug']
            folder.mkdir(parents=True, exist_ok=True)
            html = _page(lang, pair, locales, base, application, email, icons, year, lang_list)
            (folder / 'index.html').write_text(html, encoding='utf-8')
    return guide_urls(base)
