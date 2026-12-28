"""Tagline under the logo, and the short label beside the language and voice counts.

Never "real-time" or "live": DubSee follows the video's timestamps, and live
translating apps are what the "Why DubSee?" section compares it with.
"""
RAW = '''en|Video Dubbing in Step with the Picture|Dubbing in step with the picture
tr|Görüntüyle Eş Zamanlı Dublaj|Görüntüyle eş zamanlı dublaj
de|Video-Synchronisation passend zum Bild|Synchronisation passend zum Bild
fr|Doublage vidéo calé sur l’image|Doublage calé sur l’image
es|Doblaje de vídeo que sigue la imagen|Doblaje que sigue la imagen
it|Doppiaggio video che segue le immagini|Doppiaggio che segue le immagini
pt|Dobragem de vídeo que acompanha a imagem|Dobragem que acompanha a imagem
nl|Videonasynchronisatie gelijk met het beeld|Nasynchronisatie gelijk met het beeld
pl|Dubbing wideo równo z obrazem|Dubbing równo z obrazem
sv|Videodubbning som följer bilden|Dubbning som följer bilden
da|Videodubbing, der følger billedet|Dubbing, der følger billedet
fi|Videodubbaus kuvan mukana|Dubbaus kuvan mukana
el|Μεταγλώττιση βίντεο που ακολουθεί την εικόνα|Μεταγλώττιση που ακολουθεί την εικόνα
cs|Dabing videa, který jde s obrazem|Dabing, který jde s obrazem
sk|Dabing videa, ktorý ide s obrazom|Dabing, ktorý ide s obrazom
sl|Sinhronizacija videa, ki sledi sliki|Sinhronizacija, ki sledi sliki
hr|Sinkronizacija videa koja prati sliku|Sinkronizacija koja prati sliku
hu|Videószinkron a képpel együtt|Szinkron a képpel együtt
ro|Dublaj video în pas cu imaginea|Dublaj în pas cu imaginea
bg|Дублаж на видео в крак с картината|Дублаж в крак с картината
et|Video dubleerimine pildiga samas tempos|Dubleerimine pildiga samas tempos
lv|Video dublējums kopā ar attēlu|Dublējums kopā ar attēlu
lt|Vaizdo įrašų dubliavimas kartu su vaizdu|Dubliavimas kartu su vaizdu
ru|Озвучка видео в такт картинке|Озвучка в такт картинке
uk|Озвучення відео разом із зображенням|Озвучення разом із зображенням
ar|دبلجة فيديو تسير مع الصورة|دبلجة تسير مع الصورة
ja|映像に合わせた動画吹き替え|映像に合わせた吹き替え
ko|화면에 맞춘 동영상 더빙|화면에 맞춘 더빙
hi|तस्वीर के साथ चलती वीडियो डबिंग|तस्वीर के साथ चलती डबिंग
id|Sulih suara video seiring gambar|Sulih suara seiring gambar
vi|Lồng tiếng video đi cùng hình ảnh|Lồng tiếng đi cùng hình ảnh'''
ROWS = [line.split('|') for line in RAW.splitlines()]
TAGLINES = {code: tagline for code, tagline, _ in ROWS}
IN_STEP = {code: label for code, _, label in ROWS}
