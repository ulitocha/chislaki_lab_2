from decimal import Decimal, getcontext
from methods import golden

getcontext().prec = 80

c = 0.37
base = {
    "f3": (lambda x: (x - c) ** 2, lambda x: (Decimal(x) - Decimal(c)) ** 2),
    "f5": (lambda x: (x - c) ** 4, lambda x: (Decimal(x) - Decimal(c)) ** 4),
}


def decisions(history):
    result = []
    for k in range(1, len(history)):
        if history[k][1] < history[k - 1][1]:
            result.append("L")
        else:
            result.append("R")
    return result


for fname, (f, f_exact) in base.items():
    print(f"Функция {fname}")
    ref = golden(f, -2, 2, eps=1e-6)
    ref_dec = decisions(ref["history"])
    for A in [1e-12, 1.0, 1e12]:
        for B in [0.0, 1e16]:
            ft = lambda x, A=A, B=B: A * f(x) + B
            r = golden(ft, -2, 2, eps=1e-6)
            dec = decisions(r["history"])
            first = None
            for k in range(min(len(dec), len(ref_dec))):
                if dec[k] != ref_dec[k]:
                    first = k
                    break
            Ex = abs(r["x"] - c)
            print(f"  A={A:g}, B={B:g}: Nf={r['Nf']}, x={r['x']:.8f}, L={r['L']:.2e}, "
                  f"Ex={Ex:.2e}, f(x)={f(r['x']):.2e}, причина: {r['reason']}")
            if first is not None:
                a0, b0, cc, dd = r["history"][first]
                fc = ft(cc)
                fd = ft(dd)
                Ad = Decimal(A)
                Bd = Decimal(B)
                ec = Ad * f_exact(cc) + Bd
                ed = Ad * f_exact(dd) + Bd
                print(f"    первое отличие на шаге {first + 1}: c={cc:.8f}, d={dd:.8f}")
                print(f"    в float: f~(c)={fc!r}, f~(d)={fd!r}, f~(c)<=f~(d): {fc <= fd}")
                print(f"    точно:   f~(c)-f~(d)={ec - ed:.6e}, f~(c)<=f~(d): {ec <= ed}")
            else:
                print("    все сравнения такие же, как у исходной функции")