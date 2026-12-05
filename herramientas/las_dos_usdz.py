"""las-dos.usdz: mesa de serie + encordadora, una al lado de otra (para iPhone).
Uso (desde la raíz del repo): python3 herramientas/las_dos_usdz.py"""
import os, sys, tempfile, trimesh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from glb2usdz import write_usdz
we = trimesh.load('encordadora/encordadora.glb').extents[0]
dx = 0.810 / 2 + 0.3
with tempfile.TemporaryDirectory() as d:
    print(write_usdz([('mesa/mesa-cuerpo.glb', (-dx, 0, 0)), ('mesa/parrilla-22.glb', (-dx, 0, 0)),
                      ('encordadora/encordadora.glb', (we / 2 + 0.3, 0, 0))], f'{d}/dos.usdc', 'las-dos.usdz'))
