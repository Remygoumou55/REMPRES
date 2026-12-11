# Vidéo 3 — « Le premier mois » (code source)

Style unique : vue à la première personne (« tes » mains, ton badge), papier quadrillé, sous-titres en étiquettes Dymo, horloge de chantier. Animation dessinée en code (canvas), musique et effets sonores synthétisés en code (percussions métalliques, cœur, puis groove marimba). Aucune image ni son emprunté.

- `lib.js`, `chars.js` : moteur « carnet de croquis » (repris de la V1, + casque).
- `scenes.js` : 8 scènes synchronisées sur la voix off (temps mesurés par détection des silences).
- `audio.py` : musique + effets → `music.wav`, `sfx.wav`.
- `mix.sh` : mixage et assemblage final (73 s).
- `render.cjs` : rendu des 2 190 images (30 i/s) avec Playwright + ffmpeg.

Fichiers nécessaires à côté (non versionnés) : `../pages/*.jpg`, `../fonts/`, `voix.mp3`.
