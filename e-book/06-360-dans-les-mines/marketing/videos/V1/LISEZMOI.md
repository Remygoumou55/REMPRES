# Vidéo 1 — « Le rêve de Moussa » (code source)

Animation dessinée en code (canvas), musique et effets sonores synthétisés en code. Aucune image ni son emprunté.

- `lib.js` : moteur « carnet de croquis » (traits qui vibrent, aquarelle, papier).
- `chars.js` : personnages et objets dessinés.
- `scenes.js` : les 9 scènes, synchronisées sur la voix off (temps mesurés par détection des silences).
- `audio.py` : musique originale + effets sonores → `music.wav`, `sfx.wav`.
- `mix.sh` : mixage voix + musique (baissée sous la voix) + effets, puis assemblage.
- `render.cjs` : rendu des 1 455 images (30 i/s) avec Playwright + ffmpeg.

Fichiers nécessaires à côté (non versionnés) : `../pages/*.jpg` (pages du livre exportées des PDF), `../fonts/` (polices Fontsource : Kalam, Anton, Permanent Marker, Inter, Caveat), `voix.mp3` (ElevenLabs).
