#!/usr/bin/env python
# recorta o "fundo xadrez/branco" que o ChatGPT desenha (RGB sem alpha real).
# flood-fill a partir das bordas: some com o fundo claro sem furar o interior
# (contornos escuros seguram). guarda um backup _src.png.
# uso:  python _transp.py img/algum_grid.png
import sys, os
from collections import deque
from PIL import Image

def isbg(p, lum_min=176, sat_max=26):
    r, g, b, a = p
    return (r + g + b) / 3 > lum_min and (max(r, g, b) - min(r, g, b)) < sat_max

def run(path):
    src = path.replace('.png', '_src.png')
    if not os.path.exists(src):
        Image.open(path).save(src)          # backup do original
    im = Image.open(path).convert('RGBA')
    W, H = im.size; px = im.load()
    seen = bytearray(W * H); q = deque()
    for x in range(W):
        for y in (0, H - 1):
            if isbg(px[x, y]) and not seen[y*W+x]: seen[y*W+x]=1; q.append((x, y))
    for y in range(H):
        for x in (0, W - 1):
            if isbg(px[x, y]) and not seen[y*W+x]: seen[y*W+x]=1; q.append((x, y))
    n = 0
    while q:
        x, y = q.popleft(); px[x, y] = (0, 0, 0, 0); n += 1
        for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
            nx, ny = x+dx, y+dy
            if 0 <= nx < W and 0 <= ny < H and not seen[ny*W+nx] and isbg(px[nx, ny]):
                seen[ny*W+nx] = 1; q.append((nx, ny))
    im.save(path)
    print(f'{path}: {n}/{W*H} pixels -> transparentes  (backup: {src})')

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('uso: python _transp.py caminho/do/grid.png'); sys.exit(1)
    for p in sys.argv[1:]:
        run(p)
