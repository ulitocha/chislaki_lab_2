import numpy as np
import matplotlib.pyplot as plt
from methods import grid, dichotomy, golden, fibonacci

g = lambda x: min((x - 1.2) ** 2, (x + 0.8) ** 2 + 0.15)
x_star = 1.2
methods = {"сетка": grid, "дихотомия": dichotomy, "золотое сечение": golden, "Фибоначчи": fibonacci}

fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
for ax, (a, b) in zip(axes, [(-2, 2), (0.5, 2)]):
    xs = np.linspace(a, b, 1000)
    ax.plot(xs, [g(x) for x in xs])
    ax.plot([x_star], [0], "ro", label="глобальный минимум x = 1.2")
    if a < -0.8:
        ax.plot([-0.8], [0.15], "o", color="orange", label="локальный минимум x = -0.8")
    ax.set_title(f"g(x) на [{a}, {b}]")
    ax.set_xlabel("x")
    ax.set_ylabel("g(x)")
    ax.grid(True)
    ax.legend()
plt.tight_layout()
plt.savefig("task5_graph.png", dpi=120)

for a, b in [(-2, 2), (0.5, 2)]:
    print(f"Отрезок [{a}, {b}]")
    for name, m in methods.items():
        r = m(g, a, b, eps=1e-4)
        Ex = abs(r["x"] - x_star)
        Ef = r["fx"] - 0
        print(f"  {name}: Nf={r['Nf']}, L={r['L']:.2e}, x={r['x']:.6f}, Ex={Ex:.3g}, Ef={Ef:.3g}")
        lost = None
        for k in range(1, len(r["history"])):
            a0, b0, c, d = r["history"][k - 1]
            a1, b1 = r["history"][k][0], r["history"][k][1]
            if a0 <= x_star <= b0 and not (a1 <= x_star <= b1):
                lost = k
                break
        if lost is not None:
            a0, b0, c, d = r["history"][lost - 1]
            if name == "дихотомия":
                c, d = r["history"][lost][2], r["history"][lost][3]
            print(f"    1.2 выкинут на шаге {lost}: было [{a0:.4f}, {b0:.4f}], "
                  f"c={c:.4f}, d={d:.4f}, g(c)={g(c):.4f}, g(d)={g(d):.4f}, "
                  f"стало [{r['history'][lost][0]:.4f}, {r['history'][lost][1]:.4f}]")
        if name != "сетка":
            for k, h in enumerate(r["history"][:6]):
                print(f"    шаг {k}: [{h[0]:.4f}, {h[1]:.4f}]")
