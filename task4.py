import math
import pandas as pd
import matplotlib.pyplot as plt
from methods import grid, dichotomy, golden, fibonacci, PHI, fib_numbers

c = 0.37
r = 0.4
a, b = -2, 2

functions = {
    "f1": (lambda x: x, -2, lambda x: abs(x + 2)),
    "f2": (lambda x: -x, -2, lambda x: abs(x - 2)),
    "f3": (lambda x: (x - c) ** 2, 0, lambda x: abs(x - c)),
    "f4": (lambda x: abs(x - c), 0, lambda x: abs(x - c)),
    "f5": (lambda x: (x - c) ** 4, 0, lambda x: abs(x - c)),
    "f6": (lambda x: max(abs(x - c) - r, 0) ** 2, 0, lambda x: max(abs(x - c) - r, 0)),
}
methods = {"сетка": grid, "дихотомия": dichotomy, "золотое сечение": golden, "Фибоначчи": fibonacci}


def run(fname, mname, eps=None, budget=None):
    f, fmin, dist = functions[fname]
    res = methods[mname](f, a, b, eps=eps, budget=budget)
    row = {"функция": fname, "метод": mname, "eps": eps, "бюджет": budget,
           "Nf": res["Nf"], "L": res["L"], "x": res["x"],
           "Ex": None, "Ef": None, "причина": res["reason"], "итерации": res["iters"]}
    if res["x"] is not None:
        row["Ex"] = dist(res["x"])
        row["Ef"] = f(res["x"]) - fmin
    return row


print("Отдельные проверки, eps = 1e-4")
functions["f0"] = (lambda x: 1, 1, lambda x: 0)
functions["(x-2)^2"] = (lambda x: (x - 2) ** 2, 0, lambda x: abs(x - 2))
checks = pd.DataFrame([run(fn, mn, eps=1e-4) for fn in ["f0", "(x-2)^2"] for mn in methods])
print(checks[["функция", "метод", "Nf", "L", "x", "Ex", "Ef", "причина"]].to_string(index=False))
del functions["f0"]
del functions["(x-2)^2"]

rows = []
for fn in functions:
    for mn in methods:
        for eps in [1e-2, 1e-4, 1e-6]:
            rows.append(run(fn, mn, eps=eps))
acc = pd.DataFrame(rows)
acc.to_csv("task4_accuracy.csv", index=False)
print()
print("Заданная точность")
print(acc[["функция", "метод", "eps", "Nf", "L", "x", "Ex", "Ef", "причина"]].to_string(index=False))

rows = []
for fn in ["f3", "f6"]:
    for mn in methods:
        for N in [10, 20, 40]:
            rows.append(run(fn, mn, budget=N))
bud = pd.DataFrame(rows)
bud.to_csv("task4_budget.csv", index=False)
print()
print("Заданный бюджет")
print(bud[["функция", "метод", "бюджет", "Nf", "L", "x", "Ex", "Ef", "причина"]].to_string(index=False))

print()
print("Сравнение с оценками задания 3 (f3)")
L0 = b - a
for eps in [1e-2, 1e-4, 1e-6]:
    k_d = math.ceil(math.log2((L0 - eps) / eps))
    k_g = math.ceil(math.log(2 * eps / L0) / math.log(PHI))
    m = 2
    while fib_numbers(m)[m] < L0 / eps:
        m += 1
    real = acc[(acc["функция"] == "f3") & (acc["eps"] == eps)].set_index("метод")["Nf"]
    print(f"eps={eps:g}: дихотомия оценка {2 + 2 * k_d + 1}, факт {real['дихотомия']}; "
          f"золотое оценка {2 + k_g + 1 + 1}, факт {real['золотое сечение']}; "
          f"Фибоначчи оценка {m + 2}, факт {real['Фибоначчи']}")

colors = {"сетка": "tab:gray", "дихотомия": "tab:orange", "золотое сечение": "tab:green", "Фибоначчи": "tab:purple"}

fig, ax = plt.subplots(figsize=(7, 5))
epss = [1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7, 1e-8]
for mn in methods:
    ns = []
    for eps in epss:
        ns.append(run("f3", mn, eps=eps)["Nf"])
    ax.loglog(epss, ns, "o-", color=colors[mn], label=mn)
ax.axhline(10**5, color="red", linestyle="--", label="лимит сетки 10^5")
ax.set_xlabel("требуемая точность eps")
ax.set_ylabel("Nf, число вычислений")
ax.set_title("Сколько вычислений нужно для точности eps (f3)")
ax.invert_xaxis()
ax.grid(True)
ax.legend()
plt.tight_layout()
plt.savefig("task4_nf_eps.png", dpi=120)

fig, axes = plt.subplots(2, 2, figsize=(12, 9))
budgets = list(range(6, 41, 2))
for j, fn in enumerate(["f3", "f6"]):
    for mn in methods:
        Ls = []
        Exs = []
        for N in budgets:
            row = run(fn, mn, budget=N)
            Ls.append(row["L"])
            Exs.append(max(row["Ex"], 1e-17))
        axes[0][j].semilogy(budgets, Ls, "o-", markersize=3, color=colors[mn], label=mn)
        axes[1][j].semilogy(budgets, Exs, "o-", markersize=3, color=colors[mn], label=mn)
    axes[0][j].set_title(f"{fn}: длина интервала от бюджета")
    axes[1][j].set_title(f"{fn}: ошибка Ex от бюджета")
    for i in range(2):
        axes[i][j].set_xlabel("бюджет N")
        axes[i][j].grid(True)
        axes[i][j].legend()
    axes[0][j].set_ylabel("L")
    axes[1][j].set_ylabel("Ex")
plt.tight_layout()
plt.savefig("task4_budget.png", dpi=120)