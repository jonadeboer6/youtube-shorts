# Cartoon-verhalen in 3D (nieuwe stijl, sinds 27 dec 2026)
Eén waargebeurd, gek verhaal per Short: poppetjes met inktlijnen in een 3D-wereld.

Stappenplan:
1. Verhaal zoeken en elk feit controleren (minstens twee bronnen).
2. Script: gek feit in 1 zin, plek, het gaat mis, "Wait, where did it go?", "You see," met een vergelijking uit het dagelijks leven, gevolg, droge laatste zin. 55 tot 60 seconden.
3. `stem.py`: stem en tijd per woord. Daarna elk woord aan zijn regel koppelen (veld `l` in tijden.json).
4. Wereld en shots in een eigen .ts-bestand (voorbeeld: `meer.ts`). `sh bundel.sh uit.js` maakt er één bestand van.
5. `node render.js map --beelden 20,75,...`: eerst losse beelden bekijken en verbeteren.
6. `node render.js deel.mp4 --deel 0/4` (vier tegelijk), delen aan elkaar plakken.
7. Muziek en effecten (`geluid_meer.py`), alles op -14 LUFS, video helemaal nakijken, pas dan inplannen.

`lib/` komt uit github.com/mromidev/claude-animated-shorts (MIT, zie `lib/LICENSE`); de bouwhelm in toon.ts is zelf toegevoegd. Verhaal, wereld, shots en geluid zijn eigen werk.
Nodig: three@0.175, postprocessing@6.37, esbuild (npm); kokoro-onnx, openai-whisper, scipy (pip).
