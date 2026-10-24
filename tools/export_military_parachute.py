"""Adapt the original collaboration canopy to the generic per-appearance renderer.

The raster atlas is copied byte-for-byte. Only OBJ coordinates/geometry and rig
JSON are exported; the old fixed crate cords are replaced by dynamic rig cords.
"""
from pathlib import Path
import hashlib
import json
import math
import shutil

root = Path(__file__).resolve().parent.parent
source = root / 'art/model-source'
assets = root / 'src/main/resources/assets/sbw_airdrops'
model_dir = assets / 'models/entity'
model_dir.mkdir(parents=True, exist_ok=True)
texture_dir = assets / 'textures/entity'
texture_dir.mkdir(parents=True, exist_ok=True)
rig_dir = assets / 'parachute'
rig_dir.mkdir(parents=True, exist_ok=True)

original = source / 'military_parachute_original.obj'
lines = ['# Original collaboration canopy, normalized to the Air Supply model contract.',
         '# Fixed source cords removed; runtime rig supplies 12 animated suspension lines.']
groups, vertices, faces = [], [], []
counts = {'v': 0, 'vt': 0, 'vn': 0}
for line in original.read_text(encoding='utf-8').splitlines():
    if line.startswith('g suspension_line_'):
        break
    if line.startswith('#'):
        continue
    if line.startswith('mtllib '):
        line = 'mtllib military_parachute.mtl'
    elif line.startswith('g '):
        groups.append(line[2:])
    elif line.startswith('v '):
        x, y, z = map(float, line.split()[1:])
        transformed = (x / 4 + .5, (y - 3.5) / 4, z / 4 + .5)
        assert all(math.isfinite(value) for value in transformed)
        vertices.append(transformed)
        counts['v'] += 1
        line = 'v ' + ' '.join(f'{value:.8f}' for value in transformed)
    elif line.startswith('vt ') or line.startswith('vn '):
        counts[line.split()[0]] += 1
    elif line.startswith('f '):
        face = [tuple(map(int, entry.split('/'))) for entry in line.split()[1:]]
        assert len(face) == 3
        assert all(len(point) == 3 and all(0 < value <= counts[kind]
                   for kind, value in zip(['v', 'vt', 'vn'], point)) for point in face)
        faces.append(face)
    lines.append(line)

assert len([group for group in groups if group.startswith('canopy_gore_')]) == 12
assert len(groups) == 132 and len(faces) > 1000
bounds = [[min(v[axis] for v in vertices), max(v[axis] for v in vertices)] for axis in range(3)]
assert bounds[0][0] >= -.01 and bounds[0][1] <= 1.01
assert bounds[2][0] >= -.01 and bounds[2][1] <= 1.01
assert bounds[1][0] >= -.01 and .3 < bounds[1][1] < .4
(model_dir / 'military_parachute.obj').write_text('\n'.join(lines) + '\n', encoding='utf-8')
shutil.copyfile(source / 'military_parachute.png', texture_dir / 'military_parachute.png')
assert (source / 'military_parachute.png').read_bytes() == (texture_dir / 'military_parachute.png').read_bytes()

spec = json.loads((source / 'military_parachute_spec.json').read_text(encoding='utf-8'))
cords = []
for point in spec['attachment_points']:
    lower = point['lower']
    upper = point['upper']
    cords.append({
        'crate': [round((lower[0] - 8) / 16, 6), round(lower[1] / 16, 6), round((lower[2] - 8) / 16, 6)],
        'canopy': [round((upper[0] - 8) / 4 + 8, 6), round((upper[1] - 56) / 4, 6), round((upper[2] - 8) / 4 + 8, 6)],
    })
assert len(cords) == 12
rig = {
    'format': 1, 'open_width': 3.8, 'closed_width': .35,
    'open_height': 3, 'closed_height': 1.15, 'closed_vertical_scale': .23,
    'cord_width': .025, 'cord_texture': 'airdrop_supply_drops:textures/entity/canopy_ivory.png',
    'cords': cords,
}
(rig_dir / 'military_rig.json').write_text(json.dumps(rig, indent=2) + '\n', encoding='utf-8')
manifest = {
    'source': 'Original military-green canopy created for the TACZ collaboration',
    'source_obj_sha256': hashlib.sha256(original.read_bytes()).hexdigest(),
    'texture_copied_without_modification': True,
    'texture_sha256': hashlib.sha256((texture_dir / 'military_parachute.png').read_bytes()).hexdigest(),
    'canopy_groups': len(groups), 'triangles': len(faces), 'vertices': len(vertices),
    'normalized_bounds': bounds, 'dynamic_cords': len(cords),
    'normalization': 'x=x/4+0.5; y=(y-3.5)/4; z=z/4+0.5; normals and UVs preserved',
}
(source / 'EXPORT-VERIFICATION.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
print(json.dumps(manifest, indent=2))
