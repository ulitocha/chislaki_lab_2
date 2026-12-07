import matplotlib.pyplot as plt
from methods import dichotomy, golden, fibonacci, PHI

f = lambda x: (x - 0.37) ** 2
a, b = -2, 2

runs = [
    ("дихотомия, δ = 1e-3", dichotomy(f, a, b, eps=1e-6, delta=1e-3, max_iter=25)),
    ("дихотомия, δ = 1e-6", dichotomy(f, a, b, eps=1e-6, delta=1e-6)),
    ("золотое сечение", golden(f, a, b, eps=1e-6)),
    ("Фибоначчи, m = 15", fibonacci(f, a, b, budget=17)),
    ("Фибоначчи, m = 33", fibonacci(f, a, b, eps=1e-6)),
]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
for name, r in runs:
    L = [h[1] - h[0] for h in r["history"]]
    ratios = [L[k + 1] / L[k] for k in range(len(L) - 1)]
    ax1.semilogy(range(len(L)), L, "o-", markersize=3, label=name)
    ax2.plot(range(len(ratios)), ratios, "o-", markersize=3, label=name)
    print(name)
    print("  L:", [f"{x:.3g}" for x in L])
    print("  r:", [f"{x:.4f}" for x in ratios])

ax1.set_xlabel("k")
ax1.set_ylabel("L_k")
ax1.set_title("Длина интервала неопределённости")
ax1.grid(True)
ax1.legend()

ax2.axhline(PHI, color="gray", linestyle="--", label="0.618")
ax2.axhline(0.5, color="gray", linestyle=":", label="0.5")
ax2.set_xlabel("k")
ax2.set_ylabel("r_k = L_{k+1} / L_k")
ax2.set_title("Отношение соседних длин")
ax2.set_ylim(0.4, 1.05)
ax2.grid(True)
ax2.legend()

plt.tight_layout()
plt.savefig("part3.png", dpi=120)