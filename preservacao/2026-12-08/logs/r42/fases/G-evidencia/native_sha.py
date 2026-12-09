"""Calcula o sha256 canônico do projeto nativo (mesmo algoritmo de tools/video_studio.py:923).
Uso: documentação da Fase G / revisão da Fase I. Não grava nada no projeto."""
import hashlib
import os
import sys

project = sys.argv[1]
files = []
for dirpath, dirnames, filenames in os.walk(project):
    kept = []
    for name in dirnames:
        candidate = os.path.join(dirpath, name)
        if name == '.hyperframes':
            continue
        if os.path.islink(candidate):
            raise SystemExit(f'projeto nativo contem symlink: {candidate}')
        kept.append(name)
    dirnames[:] = sorted(kept)
    for name in sorted(filenames):
        abs_path = os.path.join(dirpath, name)
        if os.path.islink(abs_path):
            raise SystemExit(f'projeto nativo contem symlink: {abs_path}')
        rel = os.path.relpath(abs_path, project).replace(os.sep, '/')
        files.append((rel, abs_path))

if not any(rel == 'index.html' for rel, _ in files):
    raise SystemExit('projeto nativo sem index.html')
files.sort(key=lambda item: item[0])

digest = hashlib.sha256()
total = 0
for rel, abs_path in files:
    digest.update(rel.encode('utf-8'))
    digest.update(b'\0')
    with open(abs_path, 'rb') as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b''):
            digest.update(chunk)
    digest.update(b'\0')
    total += os.path.getsize(abs_path)

print('arquivos:', len(files), 'bytes:', total)
print('sha256:', digest.hexdigest())
for rel, abs_path in files:
    print(f'  {rel}  {os.path.getsize(abs_path)}')
