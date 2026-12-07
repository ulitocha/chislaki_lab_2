from brent import brent
from methods import golden

c = 0.37
functions = {
    "f3": lambda x: (x - c) ** 2,
    "f4": lambda x: abs(x - c),
    "f5": lambda x: (x - c) ** 4,
}

for name, f in functions.items():
    for eps in [1e-4, 1e-6]:
        g = golden(f, -2, 2, eps=eps)
        b = brent(f, -2, 2, eps=eps)
        n_par = b["types"].count("парабола")
        n_gold = b["types"].count("золотое")
        print(f"{name}, eps={eps:g}")
        print(f"  золотое сечение: Nf={g['Nf']}, x={g['x']:.8f}, Ex={abs(g['x'] - c):.2e}, L={g['L']:.2e}")
        print(f"  Брент:           Nf={b['Nf']}, x={b['x']:.8f}, Ex={abs(b['x'] - c):.2e}, L={b['L']:.2e}, "
              f"шагов: парабола {n_par}, золотое {n_gold}, причина: {b['reason']}")
        print("  типы шагов:", " ".join("П" if t == "парабола" else "З" for t in b["types"]))