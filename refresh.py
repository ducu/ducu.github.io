#!/usr/bin/env python3
"""Aduce la zi tot ce se copiază dintr-o pagină în alta, după o carte, un citat sau poze noi.

Rulează, în ordine, scripturile care există deja în folderele vecine (ca în ~/Life):

  1. trepte/build.py           coperțile și cifrele pe ani din Trepte
  2. ducu.github.io/build.py   cifrele, coperțile și mozaicul de pe pagina principală
  3. rafturi/og.py             cardul de previzualizare Rafturi
  4. ducu.github.io/og.py      cardurile pentru pagina principală, Sublinieri și Trepte

La final arată ce fișiere sunt modificate în fiecare repo. Nu importă nimic și nu face commit sau push.
Dacă un pas eșuează, se oprește acolo. Are nevoie de Pillow și de fonturile macOS, ca og.py.

    python3 refresh.py
"""
import os
import subprocess
import sys

LIFE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STEPS = [('trepte', 'build.py'), ('ducu.github.io', 'build.py'),
         ('rafturi', 'og.py'), ('ducu.github.io', 'og.py')]
REPOS = ['ducu.github.io', 'rafturi', 'sublinieri', 'trepte']


def main():
    for i, (folder, script) in enumerate(STEPS, 1):
        print(f'\n[{i}/{len(STEPS)}] {folder}/{script}', flush=True)
        cwd = os.path.join(LIFE, folder)
        code = subprocess.run([sys.executable, script], cwd=cwd).returncode
        if code:
            sys.exit(f'\nOprit la pasul {i}, {folder}/{script} (cod {code}). Pașii următori nu au rulat.')

    print('\nFișiere modificate, fără commit:')
    for repo in REPOS:
        out = subprocess.run(['git', '-C', os.path.join(LIFE, repo), 'status', '--short'],
                             capture_output=True, text=True, check=True).stdout.rstrip()
        print(f'\n{repo}\n{out}' if out else f'\n{repo}: nimic')
    print('\nUită-te pe pagini, apoi fă commit și push în fiecare repo.')


if __name__ == '__main__':
    main()
