# ducu.github.io

Pagina principală: trimite la Momente, Rafturi și Sublinieri, cu câte o previzualizare.

Pagina: https://ducu.github.io/

## Ce e în repo

- `template.html`: designul paginii.
- `build.py`: scrie `index.html` din `template.html`, cu previzualizările luate din proiectele de alături (`../momente`, `../rafturi`, `../sublinieri`, ca în `~/Life`):
  - `mosaic.webp`: câte o miniatură pentru 432 de poze din Momente, alese uniform pe ani (fără story-uri);
  - `covers/`: coperțile ultimelor 7 cărți citite din Rafturi;
  - citatele scurte din Sublinieri (până la 32 de cuvinte), din care pagina alege unul la întâmplare.

GitHub Pages servește direct branch-ul `main`, fără pas de build, așa că `index.html`, `mosaic.webp` și `covers/` sunt în repo.

## Cum se actualizează

Când vrei cifrele, coperțile și pozele la zi:

```
pip3 install pillow   # o singură dată
python3 build.py
python3 -m http.server   # http://localhost:8000
git add -A && git commit -m "Actualizare" && git push
```

Atenție: `mosaic.webp` conține poze din Momente, iar repo-ul e public.

## Card de previzualizare

`og.jpg` e cardul care apare când linkul se trimite pe WhatsApp, Facebook etc. Cardurile pentru pagina principală, Sublinieri și Trepte se generează local, din `ducu.github.io`: `python3 og.py` (Pillow și fonturile macOS); după aceea comiți `og.jpg`. Platformele țin cardul în cache: repune linkul în [Sharing Debugger](https://developers.facebook.com/tools/debug/).
