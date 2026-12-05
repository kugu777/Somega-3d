"""GLB (de build_v3) -> USDZ para el visor de Apple (iPhone).
El visor de Apple no dibuja aristas ni usa el tono por chapa (COLOR_0) y con el inox claro y metálico todo
se veía blanco, como un bloque. Por eso (05-12): el inox se parte por tonos de chapa en varios materiales,
más oscuros y con más diferencia entre ellos, y menos metálicos.

Uso:  python3 glb2usdz.py modelo.glb tmp.usdc salida.usdz
Como librería:  write_usdz([(ruta_glb, desplazamiento_xyz), ...], tmp.usdc, salida.usdz)
"""
import sys, numpy as np, trimesh
from pxr import Usd, UsdGeom, UsdShade, Sdf, Gf, UsdUtils, Vt

# inox en el iPhone: 6 tonos de gris (oscuro -> claro), poco metálico para que no refleje todo blanco
INOX_TONES = np.linspace(0.30, 0.56, 6)
INOX_METAL, INOX_ROUGH = 0.55, 0.42


def _parts(path, offset):
    """(vértices, caras, normales, color_rgb, opacidad, metal, rugosidad) de cada malla, con el inox repartido por tonos."""
    s = trimesh.load(path)
    for m in s.geometry.values():
        mat = m.visual.material
        v = m.vertices + np.asarray(offset, float)
        n = m.vertex_normals
        bc = np.array(mat.baseColorFactor, float) / 255.0
        op = bc[3] if len(bc) > 3 else 1.0
        if mat.name != 'inox':
            yield v, m.faces, n, bc[:3], op, float(mat.metallicFactor or 0), float(mat.roughnessFactor or 0.5)
            continue
        col = np.asarray(getattr(m.visual, 'vertex_attributes', {}).get('color', np.ones((len(v), 3))))[:, 0]
        fcol = col[m.faces].mean(axis=1)
        lo, hi = np.percentile(fcol, [2, 98]); hi = max(hi, lo + 1e-6)
        k = np.clip(((fcol - lo) / (hi - lo) * len(INOX_TONES)).astype(int), 0, len(INOX_TONES) - 1)
        for t in range(len(INOX_TONES)):
            sel = k == t
            if not sel.any(): continue
            used = np.unique(m.faces[sel]); remap = -np.ones(len(v), int); remap[used] = np.arange(len(used))
            g = INOX_TONES[t]
            yield v[used], remap[m.faces[sel]], n[used], np.array([g, g * 1.01, g * 1.04]), 1.0, INOX_METAL, INOX_ROUGH


def write_usdz(items, usd_tmp, usdz):
    stage = Usd.Stage.CreateNew(usd_tmp)
    UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.y)
    UsdGeom.SetStageMetersPerUnit(stage, 1.0)
    root = UsdGeom.Xform.Define(stage, "/Mesa"); stage.SetDefaultPrim(root.GetPrim())
    i = 0
    for path, off in items:
        for v, f, n, rgb, op, metal, rough in _parts(path, off):
            p = f"/Mesa/m{i}"; i += 1
            mesh = UsdGeom.Mesh.Define(stage, p)
            mesh.CreatePointsAttr(Vt.Vec3fArray.FromNumpy(v.astype(np.float32)))
            mesh.CreateFaceVertexCountsAttr(Vt.IntArray([3] * len(f)))
            mesh.CreateFaceVertexIndicesAttr(Vt.IntArray.FromNumpy(np.asarray(f).reshape(-1).astype(np.int32)))
            mesh.CreateNormalsAttr(Vt.Vec3fArray.FromNumpy(np.asarray(n).astype(np.float32)))
            mesh.SetNormalsInterpolation(UsdGeom.Tokens.vertex)
            mesh.CreateSubdivisionSchemeAttr(UsdGeom.Tokens.none)
            mesh.CreateDoubleSidedAttr(True)
            mesh.CreateExtentAttr([Gf.Vec3f(*v.min(0)), Gf.Vec3f(*v.max(0))])
            M = UsdShade.Material.Define(stage, p + "_mat")
            sh = UsdShade.Shader.Define(stage, p + "_mat/pbr")
            sh.CreateIdAttr("UsdPreviewSurface")
            sh.CreateInput("diffuseColor", Sdf.ValueTypeNames.Color3f).Set(Gf.Vec3f(*map(float, rgb)))
            if op < 1: sh.CreateInput("opacity", Sdf.ValueTypeNames.Float).Set(float(op))
            sh.CreateInput("metallic", Sdf.ValueTypeNames.Float).Set(metal)
            sh.CreateInput("roughness", Sdf.ValueTypeNames.Float).Set(rough)
            M.CreateSurfaceOutput().ConnectToSource(sh.ConnectableAPI(), "surface")
            UsdShade.MaterialBindingAPI.Apply(mesh.GetPrim()).Bind(M)
    stage.GetRootLayer().Save()
    return UsdUtils.CreateNewUsdzPackage(usd_tmp, usdz)


if __name__ == '__main__':
    src, tmp, usdz = sys.argv[1], sys.argv[2], sys.argv[3]
    print("usdz", write_usdz([(src, (0, 0, 0))], tmp, usdz))
