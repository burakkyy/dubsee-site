"""Comparison of phone apps that dub YouTube videos.

Every claim about another app comes from that app's own page. When you edit the
table, re-read the sources and change CHECKED.
"""
from html import escape
from strengths import STRENGTHS

CHECKED = {'en': '26 December 2026', 'tr': '26 Aralık 2026'}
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
  ('Free use', 'Yes, with limits', 'Yes, standard mode', 'Free trial period, then minutes', 'No, one-time price', 'Yes'),
  ('Paid plan', 'Pro: 10 voices, unlimited dubbing, background listening', 'Pro: US$9.99 a month with 600 minutes', 'Minutes are used up while dubbing', '€22.99 once (German store)', 'Optional membership'),
  ('Live streams', 'No', 'Yes', 'Yes', 'Not stated', 'Not stated'),
 ],
 'tr': [
  ('Telefon', 'Android 7.0+ ve iPhone (iOS 16.4+)', 'Diğer uygulamaları dublajlamak için Android 10+ ve iPhone (iOS 18+)', 'Yalnızca iPhone, iOS 27+', 'iPhone, iOS 13+', 'Android'),
  ('Videoyu nasıl takip eder?', 'Videonun kendi zaman damgalarını izler. Ekran kaydı ve mikrofon yok', 'Başka uygulamada çalan sesi dinler', 'Telefonda başlattığın yayının sesini kullanır', 'Videonun metnini okur ve sesi eşler', 'Videonun metnini okur, cümle cümle seslendirir'),
  ('Ses ne zaman gelir?', 'Görüntüyle eş zamanlı', 'Konuşmacıdan yaklaşık 3,3 saniye sonra (ortanca, Pro Live)', 'Video dublaj için birkaç saniye bekler, canlı yayında yaklaşık 15 saniye geriden gelir', 'Görüntüyle eş zamanlı', 'Görüntüyle eş zamanlı'),
  ('Ücretsiz kullanım', 'Var, sınırlı', 'Var, standart mod', 'Deneme süresi, sonra dakika', 'Yok, tek seferlik ücret', 'Var'),
  ('Ücretli plan', 'Pro: 10 seslendirici, sınırsız dublaj, arka planda dinleme', 'Pro: ayda 9,99 dolar, 600 dakika', 'Dublaj yaptıkça dakika harcanır', 'Tek sefer 22,99 € (Almanya mağazası)', 'İsteğe bağlı üyelik'),
  ('Canlı yayın', 'Yok', 'Var', 'Var', 'Belirtilmemiş', 'Belirtilmemiş'),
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
   '<strong>Choose DubSee</strong> if you watch recorded YouTube videos and want the voice in step with the picture, without sharing your screen. It works on Android and iPhone, including older phones, and you can start for free.',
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
   'Kaydedilmiş YouTube videoları izliyor ve ekranını paylaşmadan, görüntüyle eş zamanlı bir ses istiyorsan <strong>DubSee’yi seç</strong>. Eski telefonlar dahil Android ve iPhone’da çalışır, ücretsiz başlayabilirsin.',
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
}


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
        body = (
            f'<h2>{text["short_h"]}</h2><ul>' + ''.join(f'<li>{item}</li>' for item in text['short']) + '</ul>'
            f'<h2>{text["table_h"]}</h2>{_table(lang)}'
            f'<h2>{text["why_note"]}</h2>{cards}'
            f'<h2>{text["not_h"]}</h2><p>{text["not"]}</p>'
            f'<h2>{text["src_h"]}</h2><p>{text["src"].format(date=CHECKED[lang])}</p>'
        )
        group[lang] = {key: text[key] for key in ('slug', 'title', 'h1', 'teaser', 'description', 'faq')} | {'body': body}
    return group
