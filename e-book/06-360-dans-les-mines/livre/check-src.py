#!/usr/bin/env python3
"""Contrôle d'un fichier src/*.html modifié, par rapport à sa version git HEAD.
Usage : python3 check-src.py src/c4-ch25.html [autres fichiers...]
Vérifie : balises équilibrées ; éléments obligatoires conservés (emplacements
d'images, renvois de pages, phrase obligatoire, encadrés essentiel/checklist,
titres de fiches, « Cas fictif ») ; affiche le gain de mots."""
import re, subprocess, sys
from html.parser import HTMLParser

PHRASE = "À vérifier dans les procédures et consignes de votre site."
VOID = {'br', 'img', 'hr', 'meta', 'link', 'input', 'col', 'wbr'}

class Bal(HTMLParser):
    def __init__(self):
        super().__init__(); self.st = []; self.err = []
    def handle_starttag(self, t, a):
        if t not in VOID: self.st.append((t, self.getpos()[0]))
    def handle_endtag(self, t):
        if t in VOID: return
        if not self.st: self.err.append(f'ligne {self.getpos()[0]} : </{t}> sans ouverture'); return
        if self.st[-1][0] != t:
            # tolère les </p>, </li>, </td>, </tr> implicites
            while self.st and self.st[-1][0] in ('p', 'li', 'td', 'th', 'tr') and self.st[-1][0] != t: self.st.pop()
            if not self.st or self.st[-1][0] != t:
                self.err.append(f'ligne {self.getpos()[0]} : </{t}> ferme <{self.st[-1][0] if self.st else "?"}> (ouvert ligne {self.st[-1][1] if self.st else "?"})'); return
        self.st.pop()

def words(s): return len(re.sub(r'<[^>]+>', ' ', s).split())

def keys(s):
    return {
        'emplacements image': sorted(re.findall(r'data-img="([A-Z]\d\d)"', s)),
        'renvois de page': sorted(re.findall(r'<span class="p" (data-[a-z]+="[^"]+"(?: data-from="\d\d")?)>', s)),
        'phrase obligatoire': s.count(PHRASE),
        'essentiel': s.count('class="essentiel"'),
        'checklist': s.count('class="check"'),
        'titres h1': re.findall(r'<h1>(.*?)</h1>', s),
        'en-têtes de fiche': re.findall(r'<div class="part">(Fiche \d+)</div>', s),
        'Cas fictif': s.count('Cas fictif'),
        'sections': s.count('<section'),
    }

ok = True
for f in sys.argv[1:]:
    new = open(f).read()
    try: old = subprocess.run(['git', 'show', 'HEAD:./' + f], capture_output=True, text=True, check=True).stdout
    except Exception: old = None
    b = Bal(); b.feed(new); b.close()
    errs = list(b.err)
    left = [t for t, _ in b.st if t not in ('p', 'li', 'td', 'th', 'tr')]
    if left: errs.append('balises jamais fermées : ' + ', '.join(left))
    if old is not None:
        ko, kn = keys(old), keys(new)
        for k in ko:
            if ko[k] != kn[k]:
                if k == 'Cas fictif' and kn[k] >= ko[k]: continue
                errs.append(f'{k} changé : avant {ko[k]!r} / après {kn[k]!r}')
        print(f'{f} : {words(old)} → {words(new)} mots ({words(new) - words(old):+d})')
    for e in errs: print('  ERREUR', e); ok = False
    if not errs: print('  ok')
sys.exit(0 if ok else 1)
