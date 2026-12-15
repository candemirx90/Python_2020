import sys, meshio, numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt, matplotlib.tri as mtri
S = sys.argv[1]
fig, axs = plt.subplots(1, 2, figsize=(13, 6), constrained_layout=True)
for ax, case, title in zip(axs, ("down", "side"), ("A: 1000 N down (−Z) at leg holes", "B: 1000 N sideways (+Y) at leg holes")):
    m = meshio.read(f"{S}/{case}/result.vtu"); p, s = m.points, m.point_data["von_mises"]
    top = np.abs(p[:, 2] - 3.0) < 1e-3
    x, y, v = p[top, 0], p[top, 1], s[top]
    tri = mtri.Triangulation(x, y)
    holes = [(-25, -25), (25, -25), (-25, 25), (25, 25)]
    c = np.mean(np.stack([x[tri.triangles], y[tri.triangles]], -1), axis=1)
    tri.set_mask(np.min([np.hypot(c[:, 0] - hx, c[:, 1] - hy) for hx, hy in holes], axis=0) < 3.3)
    tc = ax.tricontourf(tri, np.clip(v, 0, 200), levels=np.linspace(0, 200, 21), cmap="turbo")
    for hx, hy in holes:
        ax.add_patch(plt.Circle((hx, hy), 6, fill=False, ls="--", lw=0.8, color="w"))
    ax.set_aspect("equal"); ax.set_title(title); ax.set_xlabel("x (mm)"); ax.set_ylabel("y (mm)")
fig.colorbar(tc, ax=axs, label="von Mises on base top face (MPa), clipped at 200 = yield", shrink=0.8)
fig.suptitle("U-bracket base, 3 mm mild steel: bolts held rigid at bores; dashed = M6 washer Ø12")
fig.savefig(f"{S}/base_stress.png", dpi=110)
print("ok")
