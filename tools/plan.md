# YouTube Shorts-plan: rankingkanaal met eigen beeld

## Vaste regels (sinds 25 dec 2026)
- Elke 2 uur een Short, dag en nacht: 12 per dag. Tijden (Europe/Amsterdam): alle oneven uren, 01:00 t/m 23:00.
- Eerst lege tijden van vandaag vullen, daarna die van morgen. Elke goede video meteen inplannen.
- Echt verschillend: ander onderwerp, andere animatie, kleuren en opbouw. Niets herhalen.
- Elk feit controleren en elke video bekijken voor het inplannen.
- Kwaliteit gaat voor aantal: minder dan 12 goede? Verdeel ze over de dag en zeg eerlijk hoeveel het er zijn.
- Precies 5 hashtags: 3 over het onderwerp plus #shorts en #viral.
- Elke video krijgt een eigen eerste reactie (firstCommentText in Metricool): korte grap over de video plus een vraag om het volgende onderwerp. Nooit dezelfde zin twee keer. Vastzetten kan alleen met de hand in YouTube.
- Van de TikTok-posts met @intentsfestival en de branch intents-clips afblijven.
- Weergaven per video bijhouden (onderaan) en waarschuwen als ze zakken.

## Short 1: klaar om te uploaden
- Bestand: `short_01_star_sizes.mp4` (30 sec, verticaal)
- Titel: **Ranking Most Insane Star Sizes 😳 (#1 is unreal)**
- Beschrijving: *Which star surprised you most? Sizes are estimates, and #1 is still debated by astronomers. #space #stars #shorts*
- Eerste reactie, zelf vastzetten: *Light needs almost 9 hours to go around #1. What should I rank next?*

**Spreek zelf de voice-over in** (Engels, in afspeelvolgorde):
1. "Number four, Rigel. Almost eighty times wider than our Sun. Mercury would barely fit outside it."
2. "Number two, VY Canis Majoris. Put it where the Sun is, and Jupiter is gone."
3. "Number five, Arcturus. Looks huge, but honestly? This is the baby of the list."
4. "Number three, Betelgeuse. You can see this one from your backyard, and it would swallow Mars."
5. "And number one, Stephenson 2-18. Scientists still argue about its size, but if they're right, light itself needs almost nine hours to go around it."

## 14 ideeën
Regel: 5 tot 7 plekken, titel in twee regels, kernwoord in kleur, #1 altijd als laatste.

**Kan ik volledig voor je maken met animaties**
1. Ranking Most Insane / Star Sizes (klaar)
2. Ranking Scariest / Black Hole Sizes
3. Ranking Deepest / Places On Earth
4. Ranking Fastest / Animals vs Usain Bolt
5. Ranking Tallest / Things Ever Built
6. Ranking Longest / Falls In The Solar System
7. Ranking Loudest / Sounds Ever Recorded
8. Ranking Craziest / Planet Gravity Jumps

**Jij filmt, ik monteer**

9. Ranking Weirdest / Dutch Snacks (proef ze en geef je mening)
10. Ranking Hardest / Bottle Flip Shots
11. Ranking Funniest / Friend Reactions (met toestemming)
12. Ranking Worst / Dollar Store Gadgets
13. Ranking Most Satisfying / Kitchen Tests
14. Ranking Hardest / Parkour Beginner Moves (alleen veilig)

## Eerste twee weken
- Kijk na 7 en 14 Shorts in YouTube Studio naar "Bekeken vs. weggeveegd" en de gemiddelde kijkduur.
- Maak meer van de 2 beste onderwerpen en stop met de slechtste.

## Checklist per Short
- [ ] Korte intro van 2 tot 3 seconden: "Today, we're ranking..."
- [ ] Beeld is zelf gemaakt, of je hebt toestemming
- [ ] Je eigen stem of mening zit erin
- [ ] 5 tot 7 plekken, volgorde geschud, #1 als laatste
- [ ] Titel in twee regels met gekleurd kernwoord

## Uploadteksten
| Short | Titel | Beschrijving |
|---|---|---|
| 1 | Ranking Most Insane Star Sizes 😳 (#1 is unreal) | Which star surprised you most? Sizes are estimates. #space #stars #shorts |
| 2 | Ranking Scariest Black Hole Sizes 😨 (#1 is unreal) | Which one scares you most? Sizes are estimates. #space #blackhole #shorts |
| 3 | Ranking Deepest Places On Earth 😱 (#1 isn't the ocean) | Would you look inside #1? #ocean #earth #shorts |
| 4 | Ranking Craziest Space Jumps 🧑‍🚀 (never jump on #1) | Based on a 50 cm jump on Earth. #space #gravity #shorts |

## Al gebruikte onderwerpen
1 star sizes, 2 black hole sizes, 3 deepest places, 4 space jumps, 5 biggest things in the universe, 6 moon replacements, 7 planet sizes, 8 fastest laps around Earth, 9 tallest things on Earth, 10 asteroid sizes, 11 most moons, 12 heartbeats, 13 hottest temperatures, 14 fastest winds, 15 biggest islands, 16 oldest animals, 17 volcanic eruptions, 18 space road trips, 19 how high things fly, 20 how slow worlds spin, 21 fast machines, 22 sea giants, 23 coldest places, 24 waterfalls, 25 heaviest teaspoons

## Eerste cijfers (24 dec 2026)
Star sizes zonder stem 842, met stem 492, black holes met stem 310.

## Beste animaties om te hergebruiken
scenes3.py `rock` (asteroiden op ware grootte), scenes2.py `orbit` (aarde) en `tall` (hoogtes). 

## Cijfers 24 dec 2026, 11:30
Star sizes zonder stem 1327, star sizes met stem 1123, black holes 1029, deepest places 5, space jumps 8 (die twee zijn net nieuw). Weergaven lezen: pagina youtube.com/shorts/ID, zoek "views".

## Cijfers 25 dec 2026, 11:10
| Short | Gepost | Weergaven |
|---|---|---|
| Star sizes zonder stem | 23 dec | 1520 |
| Tallest things | 24 dec 21:00 | 1316 |
| Star sizes met stem | 23 dec | 1241 |
| Black holes | 23 dec | 1194 |
| Biggest things in the universe | 24 dec 13:00 | 1000 |
| Fastest laps | 24 dec 17:00 | 989 |


## Nieuwe tekenmotor (tools/motor), gebruik deze
- Een video is een bestand `v/NN_naam.js`. Bekijk 11 t/m 25 als voorbeeld en maak steeds een nieuwe scene.
- Controleblad: `node render.js v/NAAM.js blad.jpg --blad`. Video: `bash maak.sh NAAM` (komt in `shorts/`).
- Nodig: node met playwright (Chromium), ffmpeg en python3 met numpy.
- Geluidseffecten in `events`: beat, boom, tik, ruis, zap, toon.
- Daarna: beeld bekijken, committen, pushen, raw-link met commit-hash testen en inplannen via Metricool.

## Nog te maken (feiten eerst controleren)
loudest sounds, fastest animals, longest rivers, most expensive materials, biggest dinosaurs, strongest bites, biggest craters, longest bridges, smallest things, biggest deserts, tallest mountains in the solar system, brightest things

## Stand 26 dec 2026, 11:24

- **Metricool-limiet bereikt**: gratis plan = 20 geplaatste posts per kalendermaand, YouTube en TikTok samen. In december geplaatst: 8 Shorts + 12 TikToks. Sinds 25 dec 21:00 geven posts de fout "You have reached your Metricool account limit". Komt op 1 januari vrij.
- Zolang de limiet geldt: geen nieuwe video's maken. Eerst de 13 klaarliggende Shorts uit shorts/KLAAR.md plaatsen. Kijk altijd eerst of er posts met status ERROR in de planning staan.
- Weergaven: Star sizes zonder stem 1612, Tallest 1377, Star sizes met stem 1273, Biggest things 1214, Black holes 1197, Fastest laps 1195, Planet sizes 1132 (18 uur oud), Moon replacements 1021 (22 uur), Most moons 709 (20 uur), Heartbeats 20 (16 uur), Asteroids 6 (14 uur).
- Op 25 dec gingen er 5 Shorts online; de laatste twee kregen bijna geen weergaven. Mogelijk te veel op een dag, niet bewezen.
- Eerste reacties via Metricool werken: gecontroleerd bij Most moons, Planet sizes en Heartbeats.

## Stand 27 dec 2026, 11:24

- Limiet geldt nog; alle posts van 26 dec gaven dezelfde fout. Geen nieuwe video's gemaakt.
- De 13 klaarliggende Shorts zijn verplaatst naar 1 t/m 5 januari, om 13:00, 17:00 en 21:00 (5 jan alleen 13:00). Voorlopig 3 per dag, omdat gratis maar 20 posts per maand mag. Jona moet nog kiezen: betalen of gratis, en 3 of 12 per dag. Niet dubbel inplannen.
- Plaatst Jona er zelf een uit shorts/KLAAR.md, haal die dan uit de planning.
- Weergaven: Star sizes zonder stem 1720, Tallest 1383, Star sizes met stem 1297, Moon replacements 1247, Biggest things 1218, Black holes 1204, Fastest laps 1195, Planet sizes 1167, Most moons 1143, Heartbeats 43 (40 uur oud), Asteroids 13 (38 uur oud).

## Stand 27 dec 2026, 15:15
- De eigenaar wil alle klare video's zelf krijgen en zelf plaatsen. Nieuwe video's dus sturen met titel, beschrijving en eerste reactie, en niet in januari inplannen.
- Nieuwe stijl: cartoon-verhalen in 3D, zie `cartoon3d/README.md`. Eerste video: short 26, Lake Peigneur (1980). Dit onderwerp niet herhalen.

## Stand 28 dec 2026, 11:25
- **Patroon: alleen de eerste 3 uploads van een dag krijgen weergaven.** 23 dec: 5 geplaatst, nr. 4 en 5 bleven op 5 en 8. 24 dec: 3 geplaatst, alle 3 goed (1100-1300). 25 dec: 5 geplaatst, nr. 4 en 5 bleven op 48 en 14. 27 dec: 7 geplaatst, eerste 3 kregen 341, 628 en 1052, de laatste 4 kregen 2 tot 4. Niet officieel bevestigd door YouTube, wel 4 dagen op rij gezien. Advies: hoogstens 3 per dag, over de dag verspreid.
- Weergaven: Lake Peigneur 1052 (16 uur oud, eerste cartoon, snelste start), Fastest winds 628 (20 uur), Hottest 341 (20 uur), Whale 3, Vasa 2, Emu 4 (12 uur), Eiffel 2 (10 uur). Ouder: Planet sizes 1280, Moon replacements 1253, Most moons 1139, Heartbeats 48, Asteroids 14.
- De eigenaar plaatste Hottest temperatures en Fastest winds zelf. Die staan ook nog in Metricool op 2 januari (13:00 en 21:00): dubbel.
- Nog niet geplaatst: marathon 1904 en 11 rankings. Wacht op stem: soldaat-beer.
- Metricool geeft geen kijkduur per video (leeg veld).
