import math


class Func:
    def __init__(self, f):
        self.f = f
        self.memo = {}
        self.N = 0

    def __call__(self, x):
        if x not in self.memo:
            self.memo[x] = self.f(x)
            self.N += 1
        return self.memo[x]


def finish(F, a, b, iters, reason, history, extra=None):
    x = (a + b) / 2
    fx = F(x)
    result = {"x": x, "fx": fx, "a": a, "b": b, "L": b - a,
              "iters": iters, "Nf": F.N, "reason": reason, "history": history}
    if extra:
        result.update(extra)
    return result


def grid(f, a, b, eps=None, budget=None, limit=10**5):
    F = Func(f)
    if budget is not None:
        n = budget - 1
    else:
        n = math.ceil((b - a) / eps) + 1
        if n > limit:
            return {"x": None, "fx": None, "a": a, "b": b, "L": None, "iters": 0,
                    "Nf": n, "reason": "превышен лимит", "history": []}
    h = (b - a) / (n - 1)
    xs = [a + i * h for i in range(n - 1)] + [b]
    F(a)
    F(b)
    values = [F(x) for x in xs]
    i = values.index(min(values))
    left = xs[max(i - 1, 0)]
    right = xs[min(i + 1, n - 1)]
    if budget is not None:
        reason = "бюджет"
    else:
        reason = "точность"
    return finish(F, left, right, 1, reason, [(a, b)])


def dichotomy(f, a, b, eps=None, budget=None, delta=None, max_iter=10000):
    F = Func(f)
    F(a)
    F(b)
    if delta is None:
        delta = eps if eps is not None else 1e-6
    history = [(a, b, None, None)]
    k = 0
    reason = "лимит итераций"
    while k < max_iter:
        if eps is not None and b - a <= 2 * eps:
            reason = "точность"
            break
        if budget is not None and F.N + 2 + 1 > budget:
            reason = "бюджет"
            break
        mid = (a + b) / 2
        c = mid - delta / 2
        d = mid + delta / 2
        if not (a < c < d < b):
            reason = "округление"
            break
        if F(c) <= F(d):
            b = d
        else:
            a = c
        k += 1
        history.append((a, b, c, d))
    return finish(F, a, b, k, reason, history)


PHI = (math.sqrt(5) - 1) / 2


def golden(f, a, b, eps=None, budget=None, max_iter=10000):
    F = Func(f)
    F(a)
    F(b)
    c = b - PHI * (b - a)
    d = a + PHI * (b - a)
    history = [(a, b, c, d)]
    k = 0
    reason = "лимит итераций"
    while k < max_iter:
        if eps is not None and b - a <= 2 * eps:
            reason = "точность"
            break
        new = 0
        if c not in F.memo:
            new += 1
        if d not in F.memo:
            new += 1
        if budget is not None and F.N + new + 1 > budget:
            reason = "бюджет"
            break
        if not (a < c < d < b):
            reason = "округление"
            break
        if F(c) <= F(d):
            b = d
            d = c
            c = b - PHI * (b - a)
        else:
            a = c
            c = d
            d = a + PHI * (b - a)
        k += 1
        history.append((a, b, c, d))
    return finish(F, a, b, k, reason, history)


def fib_numbers(m):
    F = [1, 1]
    while len(F) <= m:
        F.append(F[-1] + F[-2])
    return F


def fibonacci(f, a, b, eps=None, budget=None):
    F = Func(f)
    F(a)
    F(b)
    if budget is not None:
        m = budget - 2
    else:
        m = 2
        while fib_numbers(m)[m] < (b - a) / eps:
            m += 1
    Fib = fib_numbers(m)
    L0 = b - a
    c = a + Fib[m - 2] / Fib[m] * L0
    d = a + Fib[m - 1] / Fib[m] * L0
    history = [(a, b, c, d)]
    k = 0
    reason = "точность" if budget is None else "бюджет"
    for n in range(m, 2, -1):
        if not (a < c < d < b):
            reason = "округление"
            break
        if F(c) <= F(d):
            b = d
            d = c
            c = a + Fib[n - 3] / Fib[n - 1] * (b - a)
        else:
            a = c
            c = d
            d = a + Fib[n - 2] / Fib[n - 1] * (b - a)
        k += 1
        history.append((a, b, c, d))
    return finish(F, a, b, k, reason, history, {"m": m})
