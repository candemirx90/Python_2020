import sys, meshio, numpy as np
for case in sys.argv[1:]:
    m = meshio.read(f"{case}/result.vtu")
    p, s = m.points, m.point_data["von_mises"]
    holes = np.array([(-25, -25), (25, -25), (-25, 25), (25, 25)])
    d_hole = np.min(np.linalg.norm(p[:, None, :2] - holes[None], axis=2), axis=1)
    base = p[:, 2] <= 3.01
    print(f"== {case.split('/')[-1]}  peak (VTU corner nodes) {s.max():.0f} MPa")
    for r in (3.3, 4.5, 6.0, 8.0, 10.0):          # 3.3 = bore edge, 6 = M6 washer radius
        keep = ~(base & (d_hole < r + 1e-6))
        i = np.argmax(np.where(keep, s, 0))
        print(f"  outside {r:4.1f} mm of bolt axes: max {s[keep].max():6.0f} MPa at {np.round(p[i],1)}")
    bend = (np.abs(np.abs(p[:, 0]) - 47) < 5) & (p[:, 2] < 9)
    leg = (np.abs(p[:, 0]) > 46.9) & (p[:, 2] > 9)
    legh = leg & (np.min(np.linalg.norm(p[:, None, 1:] - np.array([(-25, 65), (25, 65)])[None], axis=2), axis=1) < 6)
    print(f"  bends: max {s[bend].max():.0f} MPa | legs (above bend): max {s[leg].max():.0f} MPa | around leg holes: {s[legh].max():.0f} MPa")
