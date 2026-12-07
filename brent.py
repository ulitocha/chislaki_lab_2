from methods import Func

C = 0.3819660112501051


def vertex(x1, x2, x3, f1, f2, f3):
    d12 = (f2 - f1) / (x2 - x1)
    d23 = (f3 - f2) / (x3 - x2)
    A = (d23 - d12) / (x3 - x1)
    if A <= 0:
        return None
    return (x1 + x2) / 2 - d12 / (2 * A)


def brent(f, a, b, eps, max_iter=1000):
    F = Func(f)
    F(a)
    F(b)
    tol = eps / 3
    x = w = v = a + C * (b - a)
    fx = fw = fv = F(x)
    step = 0
    step_before = 0
    types = []
    history = [(a, b)]
    reason = "лимит итераций"
    for k in range(max_iter):
        m = (a + b) / 2
        if max(x - a, b - x) <= eps:
            reason = "точность"
            break
        u = None
        if x != w and x != v and w != v:
            u = vertex(x, w, v, fx, fw, fv)
            if u is not None:
                ok_inside = a + tol <= u <= b - tol
                ok_short = abs(u - x) < step_before / 2
                if not (ok_inside and ok_short):
                    u = None
        if u is not None:
            if abs(u - x) < tol:
                u = x + tol if x < m else x - tol
            types.append("парабола")
        else:
            if x < m:
                u = x + C * (b - x)
            else:
                u = x - C * (x - a)
            if abs(u - x) < tol:
                u = x + tol if x < m else x - tol
            types.append("золотое")
        step_before = step
        step = abs(u - x)
        fu = F(u)
        if fu <= fx:
            if u >= x:
                a = x
            else:
                b = x
            v, fv = w, fw
            w, fw = x, fx
            x, fx = u, fu
        else:
            if u < x:
                a = u
            else:
                b = u
            if fu <= fw or w == x:
                v, fv = w, fw
                w, fw = u, fu
            elif fu <= fv or v == x or v == w:
                v, fv = u, fu
        history.append((a, b))
    return {"x": x, "fx": fx, "a": a, "b": b, "L": b - a, "iters": len(types),
            "Nf": F.N, "reason": reason, "types": types, "history": history}