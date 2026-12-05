"""USDZ para iPhone de cada configuración de la mesa (el visor de Apple no monta piezas sueltas).
Uso: python3 catalogo_usdz.py DIR_GLB DIR_SALIDA
Nombres: mesa-p22-t0-r0.usdz  (p = parrilla 22/16, t = tolva 0/1, r = rampa 0/1)"""
import os, sys, itertools, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from glb2usdz import write_usdz
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
for p, t, r in itertools.product(('22', '16'), (0, 1), (0, 1)):
    files = ['mesa-cuerpo', f'parrilla-{p}'] + (['tolva'] if t else []) + (['rampa'] if r else [])
    name = f'mesa-p{p}-t{t}-r{r}'
    with tempfile.TemporaryDirectory() as d:
        write_usdz([(f'{src}/{f}.glb', (0, 0, 0)) for f in files], f'{d}/{name}.usdc', f'{out}/{name}.usdz')
    print(name, os.path.getsize(f'{out}/{name}.usdz') // 1024, 'KB')
