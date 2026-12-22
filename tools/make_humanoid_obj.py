# -*- coding: utf-8 -*-
"""make_humanoid_obj.py - scripted 3D placeholder (pure stdlib, Blender/Unity importable).
Outputs Wavefront OBJ of a simple humanoid (head/torso/limbs boxes) + manifest summary."""
import argparse, hashlib, math, os, sys

def box(v, f, cx, cy, cz, sx, sy, sz):
    x0, x1 = cx - sx / 2, cx + sx / 2
    y0, y1 = cy - sy / 2, cy + sy / 2
    z0, z1 = cz - sz / 2, cz + sz / 2
    p = [
        (x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
        (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1),
    ]
    i0 = len(v)
    v.extend(p)
    quads = [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4),
             (2, 3, 7, 6), (0, 3, 7, 4), (1, 2, 6, 5)]
    for q in quads:
        f.append((i0 + q[0] + 1, i0 + q[1] + 1, i0 + q[2] + 1, i0 + q[3] + 1))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--name', default='cairn_placeholder')
    a = ap.parse_args()
    v, f = [], []
    box(v, f, 0, 1.55, 0, 0.24, 0.26, 0.24)   # head
    box(v, f, 0, 1.05, 0, 0.56, 0.80, 0.30)   # torso
    box(v, f, 0, 0.38, 0, 0.30, 0.60, 0.26)   # hip
    box(v, f, -0.21, 0.75, 0, 0.14, 0.62, 0.14)  # left arm
    box(v, f, 0.21, 0.75, 0, 0.14, 0.62, 0.14)   # right arm
    box(v, f, -0.10, -0.34, 0, 0.14, 0.72, 0.14) # left leg
    box(v, f, 0.10, -0.34, 0, 0.14, 0.72, 0.14)  # right leg
    lines = ['# cairn self 3D placeholder (scripted; L0 asset)',
             'o ' + a.name, '']
    for x, y, z in v:
        lines.append('v %.4f %.4f %.4f' % (x, y, z))
    for q in f:
        lines.append('f %d %d %d %d' % q)
    body = '\n'.join(lines) + '\n'
    with open(a.out, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(body)
    sha = hashlib.sha256(body.encode('utf-8')).hexdigest()
    print(json_out := '{"ok": true, "out": "%s", "vertices": %d, "faces": %d, "bytes": %d, "sha256": "%s"}' % (a.out, len(v), len(f), len(body.encode('utf-8')), sha))
    return 0

if __name__ == '__main__':
    sys.exit(main())
