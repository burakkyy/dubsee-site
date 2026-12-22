"""Companions to the existing YouTube listening guide."""
from html import escape

# Guide index, breadcrumb, sections, app labels, and cross-links.
LABELS = {
 'de': ('YouTube auf Deutsch', 'Startseite', 'Fragen und Antworten', 'Mehr zu DubSee', 'Wenn die Übersetzung ausbleibt', 'de_DE'),
 'es': ('YouTube en español', 'Inicio', 'Preguntas frecuentes', 'Más sobre DubSee', 'Si no se oye la traducción', 'es_ES'),
 'it': ('YouTube in italiano', 'Home', 'Domande frequenti', 'Scopri DubSee', 'Se non senti la traduzione', 'it_IT'),
 'pt-br': ('YouTube em português', 'Início', 'Perguntas frequentes', 'Conheça o DubSee', 'Se a dublagem não funcionar', 'pt_BR'),
 'pt': ('YouTube em português', 'Início', 'Perguntas frequentes', 'Conhece o DubSee', 'Se não ouvires a tradução', 'pt_PT'),
 'fr': ('YouTube en français', 'Accueil', 'Questions fréquentes', 'Découvrir DubSee', 'Si vous n’entendez pas la traduction', 'fr_FR'),
 'pl': ('YouTube po polsku', 'Strona główna', 'Częste pytania', 'Poznaj DubSee', 'Gdy nie słychać tłumaczenia', 'pl_PL'),
 'nl': ('YouTube in het Nederlands', 'Startpagina', 'Veelgestelde vragen', 'Ontdek DubSee', 'Als je de vertaling niet hoort', 'nl_NL'),
}

# Slug, title, question, summary, built-in audio, device instructions, diagnostics, FAQ.
ROWS = {
 'de': (
    'youtube-videos-auf-deutsch-anhoeren', 'YouTube ohne deutsche Tonspur auf dem Handy hören',
    'Wie kann ich englische YouTube-Videos auf Deutsch hören?',
    'Prüfe zuerst die Tonspur. Fehlt Deutsch, kannst du in DubSee auf Android und iPhone die Untertitel übersetzen und vorlesen lassen.',
    'Öffne im YouTube-Player die Einstellungen. Gibt es unter „Audiotrack“ eine deutsche Fassung, wähle sie aus. „Untertitel“ ändert dagegen nur den Text auf dem Bildschirm.',
    'Tippe bei einem Video mit Untertiteln auf „Teilen“ und wähle DubSee. Fehlt die App in der Liste, tippe auf „Link kopieren“ und füge ihn in DubSee ein. Wähle Deutsch und starte die Wiedergabe.',
    'Tippe auf „Teilen“ und öffne die Liste der Apps. Wähle DubSee oder kopiere den Link in die App. Bei einem Sprachkurs kannst du den Originalton leise mitlaufen lassen und beide Untertitel vergleichen.',
    'Teste ein normales Video mit sichtbaren Untertiteln. DubSee muss die Untertitel abrufen und das Video in der App abspielen können. Shorts und Livestreams werden nicht unterstützt. Hörst du beide Stimmen gleich laut, senke separat die Lautstärke des Originals.',
    'Brauche ich deutsche Untertitel?', 'Nein. DubSee kann auch zugängliche englische Untertitel ins Deutsche übersetzen. Die Zeitangaben bestimmen, wann die Stimme einsetzt.',
    'Kann ich eine synchronisierte Datei speichern?', 'DubSee spielt die Übersetzung beim Ansehen ab. In der Bibliothek speicherst du den Videolink, keine neue Videodatei.'),
 'es': (
    'escuchar-youtube-en-espanol', 'YouTube sin audio en español en el móvil',
    '¿Cómo ver un vídeo de YouTube en inglés doblado al español?',
    'Comprueba si YouTube ofrece una pista en español. Si solo hay subtítulos, puedes escuchar su traducción con DubSee en el móvil.',
    'Abre los ajustes del reproductor de YouTube. Si aparece «Pista de audio» y ves español, selecciónalo. La opción de subtítulos cambia el texto en pantalla, pero no la voz.',
    'Pulsa Compartir, elige DubSee y selecciona español. Si no aparece en el menú, pulsa Copiar enlace y pégalo en DubSee. Para seguir una receta sin mirar los subtítulos, baja el audio original y sube la voz traducida.',
    'Abre la hoja de compartir desde YouTube y busca DubSee en la lista de apps. También puedes pegar el enlace. Elige español, reproduce el vídeo y compara los subtítulos en ambos idiomas si estás aprendiendo inglés.',
    'Prueba con un vídeo normal con subtítulos. DubSee debe poder leerlos y reproducir el vídeo dentro de la app. Algunos vídeos tienen restricciones de reproducción o de región. No se admiten Shorts ni emisiones en directo.',
    '¿Necesito subtítulos en español?', 'No. Si los subtítulos en inglés son accesibles, DubSee los traduce y usa sus marcas de tiempo para sincronizar la voz.',
    '¿Puedo descargar el vídeo doblado?', 'El doblaje se escucha al reproducir el vídeo. Lo que guardas en la biblioteca es el enlace al vídeo.'),
 'it': (
    'ascoltare-youtube-in-italiano', 'YouTube senza audio in italiano su Android e iPhone',
    'Come vedere un video di YouTube in inglese doppiato in italiano?',
    'Controlla le tracce audio del video. Se manca quella in italiano, puoi ascoltare con DubSee la traduzione dei sottotitoli sul telefono.',
    'Apri le impostazioni del video su YouTube. Se trovi la voce «Traccia audio», verifica se è disponibile l’italiano. Attivando solo i sottotitoli cambia il testo sullo schermo e rimane la voce originale.',
    'Tocca Condividi, scegli DubSee e seleziona italiano. Se l’app non compare, tocca Copia link e incollalo in DubSee. Avvia il video e abbassa l’audio originale per distinguere meglio la voce italiana.',
    'Nel menu di condivisione di YouTube cerca DubSee tra le app oppure copia il link e incollalo in DubSee. Seleziona italiano. Durante una lezione puoi affiancare i sottotitoli originali alla traduzione per controllare i termini tecnici.',
    'Verifica che il video abbia sottotitoli accessibili e che sia consentita la riproduzione in un’app esterna. Prova con un’altra lezione registrata per capire se il problema riguarda quel video. Shorts e dirette non sono supportati.',
    'Servono sottotitoli già tradotti in italiano?', 'No. DubSee può tradurre i sottotitoli inglesi accessibili e usare i loro tempi per leggere ogni frase.',
    'Posso esportare una copia doppiata?', 'La voce viene riprodotta mentre guardi il video. Nella libreria puoi salvare il link e riprendere la visione.'),
 'pt-br': (
    'assistir-youtube-dublado-no-celular', 'YouTube dublado em português no celular',
    'Como assistir a um vídeo em inglês dublado em português no celular?',
    'Veja se o YouTube já oferece áudio em português. Se não tiver essa opção, o DubSee pode traduzir e ler as legendas em voz alta no Android ou iPhone.',
    'Abra as configurações do vídeo no YouTube. Se aparecer a opção de faixa de áudio, procure português. Ativar só as legendas traduzidas muda o texto na tela e mantém a fala original.',
    'Toque em Compartilhar e selecione o DubSee. Se o app não aparecer, toque em Copiar link e cole no DubSee. Escolha português e dê o play. Para acompanhar uma aula sem duas vozes ao mesmo tempo, baixe o volume original e aumente o da dublagem.',
    'No YouTube, toque em Compartilhar e procure o DubSee na lista de apps. Você também pode copiar e colar o link. Selecione português e inicie o vídeo. Para estudar inglês, deixe o áudio original baixo e acompanhe as duas legendas.',
    'Teste um vídeo comum com legendas disponíveis. O app precisa acessar as legendas e reproduzir o vídeo dentro do player. Restrições regionais ou de reprodução podem bloquear um vídeo específico. Shorts e transmissões ao vivo não são compatíveis.',
    'O vídeo precisa ter legenda em português?', 'Não. Se o DubSee conseguir acessar as legendas em inglês, ele traduz o texto e usa os horários das falas para sincronizar a voz.',
    'Dá para baixar o vídeo dublado?', 'A dublagem toca enquanto você assiste. Ao salvar na biblioteca, você guarda o link para assistir de novo, sem gerar outro arquivo de vídeo.'),
 'pt': (
    'ouvir-youtube-em-portugues', 'YouTube com dobragem em português no telemóvel',
    'Como ouvir em português um vídeo do YouTube em inglês?',
    'Verifica as opções de áudio do YouTube. Se não houver uma faixa em português, podes ouvir a tradução das legendas no DubSee.',
    'Abre as definições do leitor e procura a faixa de áudio em português. Ao escolheres só as legendas, o som original mantém-se.',
    'Toca em Partilhar e escolhe o DubSee ou copia a ligação para a aplicação. Seleciona português, inicia o vídeo e baixa o volume do som original.',
    'No menu de partilha, procura o DubSee. Se não aparecer, cola a ligação na aplicação. Para estudar inglês, acompanha as legendas originais e a tradução em simultâneo.',
    'Experimenta um vídeo com legendas acessíveis que permita a reprodução noutras aplicações. Os Shorts e as transmissões em direto não são compatíveis.',
    'Preciso de legendas em português?', 'Não. Podes utilizar legendas em inglês que a aplicação consiga ler e traduzir.',
    'Posso guardar a dobragem?', 'Ouve a tradução durante a reprodução. Na biblioteca podes guardar a ligação para retomar o vídeo.'),
 'fr': (
    'ecouter-youtube-en-francais', 'Écouter YouTube en français sur Android et iPhone',
    'Comment regarder une vidéo YouTube en anglais avec un doublage français ?',
    'Si la piste française manque, DubSee peut lire la traduction des sous-titres pendant que vous regardez la vidéo sur votre téléphone.',
    'Ouvrez les paramètres de la vidéo dans YouTube. Si le menu des pistes audio propose le français, sélectionnez-le. Activer simplement les sous-titres laisse la voix d’origine.',
    'Appuyez sur Partager et choisissez DubSee ou copiez le lien dans l’application. Sélectionnez le français et baissez le son original pour suivre une démonstration sans lire l’écran.',
    'Cherchez DubSee dans le menu de partage de YouTube. Vous pouvez aussi coller le lien dans l’application. Choisissez le français et comparez les deux sous-titres pour vérifier un terme.',
    'Essayez une vidéo enregistrée avec des sous-titres accessibles. La lecture dans une application externe doit être autorisée. Les Shorts et les directs ne sont pas pris en charge.',
    'Faut-il des sous-titres en français ?', 'Non. DubSee peut traduire les sous-titres anglais et synchroniser la voix grâce à leurs repères temporels.',
    'Puis-je exporter le doublage ?', 'Vous écoutez la traduction pendant la lecture. La bibliothèque conserve le lien vers la vidéo.'),
 'nl': (
    'youtube-in-het-nederlands-luisteren', 'YouTube in het Nederlands op je telefoon',
    'Hoe luister ik in het Nederlands naar een Engelse YouTube-video?',
    'Kijk eerst of YouTube Nederlandse audio heeft. Anders kan DubSee de ondertiteling vertalen en voorlezen terwijl je kijkt.',
    'Open de instellingen van de speler. Kies Nederlands als die audiotrack beschikbaar is. Ondertiteling verandert alleen de tekst in beeld.',
    'Tik op Delen en kies DubSee. Staat de app er niet bij, kopieer dan de link en plak die in de app. Kies Nederlands en zet het oorspronkelijke geluid zachter.',
    'Kies DubSee in het deelmenu of plak de link in de app. Start de video in het Nederlands. Vergelijk bij een taalles de Engelse tekst met de vertaling.',
    'Probeer een gewone video met toegankelijke ondertiteling die ook buiten YouTube mag worden afgespeeld. Shorts en livestreams worden niet ondersteund.',
    'Heb ik Nederlandse ondertiteling nodig?', 'Nee, DubSee kan de Engelse ondertiteling vertalen en de tijdcodes gebruiken om de tekst voor te lezen.',
    'Kan ik de vertaling downloaden?', 'Je hoort de vertaling tijdens het kijken. Je kunt de link naar de video in je bibliotheek bewaren.'),
 'pl': (
    'youtube-z-polskim-lektorem', 'YouTube z polskim lektorem na telefonie',
    'Jak oglądać angielskie filmy na YouTube z polskim lektorem?',
    'Sprawdź ścieżki dźwiękowe w YouTube. Jeśli nie ma polskiej wersji, DubSee może przetłumaczyć i odczytać dostępne napisy.',
    'W ustawieniach filmu wybierz polską ścieżkę dźwiękową, jeśli jest dostępna. Włączenie samych napisów zmienia tylko tekst na ekranie.',
    'Wybierz Udostępnij i DubSee. Jeśli aplikacji nie ma na liście, skopiuj link i wklej go w DubSee. Wybierz język polski i przycisz oryginalny dźwięk.',
    'Otwórz menu udostępniania w YouTube. Wybierz DubSee lub wklej link w aplikacji. Włącz film po polsku i porównaj tekst oryginału z tłumaczeniem.',
    'Sprawdź, czy aplikacja ma dostęp do napisów i może odtworzyć film poza YouTube. Krótkie filmy Shorts i transmisje na żywo nie są obsługiwane.',
    'Czy film musi mieć polskie napisy?', 'Nie. DubSee może przetłumaczyć angielskie napisy i dopasować głos do czasu wyświetlania tekstu.',
    'Czy można pobrać film z lektorem?', 'Tłumaczenie słychać podczas oglądania. W bibliotece można zapisać link do filmu.'),
}


def entries():
    for code, row in ROWS.items():
        slug, title, h1, summary, audio, android, iphone, fix, q1, a1, q2, a2 = row
        sections = [('YouTube', audio), ('Android', android), ('iPhone', iphone), (LABELS[code][4], fix)]
        yield code, dict(slug=slug, title=title+' | DubSee', h1=h1, description=summary,
                         teaser=summary, faq=[(q1,a1),(q2,a2)],
                         body=''.join(f'<h2>{escape(h)}</h2><p>{escape(p)}</p>' for h,p in sections))
