"""
verificacion_eml.py
====================
Verificación numérica de las identidades EML demostradas en el reporte técnico.
Proyecto Final — Matemáticas Discretas II — UNAL 2026

Uso:
    python verificacion_eml.py

Requiere: numpy
"""

import numpy as np

# ── OPERADOR BASE ─────────────────────────────────────────────────────────────
def eml(x, y):
    """Operador EML: eml(x, y) = exp(x) - ln(y)"""
    return np.exp(x) - np.log(y)


# ── FUNCIONES DERIVADAS DESDE EML ─────────────────────────────────────────────
def eml_e():
    """Constante e = eml(1, 1)  [Proposición 3.1]"""
    return eml(1, 1)

def eml_exp(x):
    """exp(x) = eml(x, 1)  [Proposición 3.2]"""
    return eml(x, 1)

def eml_ln(x):
    """ln(x) = eml(1, eml(eml(1, x), 1))  [Proposición 3.3]"""
    return eml(1, eml(eml(1, x), 1))

def eml_sub(x, y):
    """x - y = eml(ln(x), exp(y))  [Proposición 3.4]  — requiere x > 0"""
    return eml(np.log(x), np.exp(y))

def eml_mul(x, y):
    """x * y = exp(ln(x) + ln(y))  [Proposición 3.5]  — requiere x, y > 0"""
    return np.exp(np.log(x) + np.log(y))

def eml_div(x, y):
    """x / y = exp(ln(x) - ln(y))  [Proposición 3.6]  — requiere x, y > 0"""
    return np.exp(np.log(x) - np.log(y))


# ── VERIFICADOR ───────────────────────────────────────────────────────────────
class Verificador:
    def __init__(self):
        self.resultados = []
        self.total = 0
        self.ok = 0

    def verificar(self, nombre, obtenido, esperado, tol=1e-10):
        self.total += 1
        error = np.max(np.abs(np.array(obtenido) - np.array(esperado)))
        paso = error < tol
        if paso:
            self.ok += 1
        estado = "✓ OK" if paso else "✗ FALLO"
        self.resultados.append((nombre, error, estado))
        return paso

    def reporte(self):
        print("\n" + "="*65)
        print("  VERIFICACIÓN NUMÉRICA — IDENTIDADES EML")
        print("  Matemáticas Discretas II · UNAL 2026")
        print("="*65)
        print(f"  {'Identidad':<42} {'Error máx':>12}  Estado")
        print("-"*65)
        for nombre, error, estado in self.resultados:
            print(f"  {nombre:<42} {error:>12.2e}  {estado}")
        print("-"*65)
        print(f"  Resultado: {self.ok}/{self.total} identidades verificadas correctamente")
        print("="*65 + "\n")


# ── PRUEBAS ───────────────────────────────────────────────────────────────────
def main():
    v = Verificador()
    rng = np.random.default_rng(42)

    # ── Prop 3.1: e = eml(1,1) ────────────────────────────────────────────────
    v.verificar(
        "e = eml(1, 1)",
        eml_e(),
        np.e
    )

    # ── Prop 3.2: exp(x) = eml(x, 1) ─────────────────────────────────────────
    x = rng.uniform(-5, 5, 1000)
    v.verificar(
        "exp(x) = eml(x, 1)",
        eml_exp(x),
        np.exp(x)
    )

    # ── Prop 3.3: ln(x) = eml(1, eml(eml(1,x), 1)) ──────────────────────────
    x_pos = rng.uniform(0.01, 20, 1000)
    v.verificar(
        "ln(x) = eml(1, eml(eml(1,x), 1))",
        eml_ln(x_pos),
        np.log(x_pos)
    )

    # ── Prop 3.4: x - y = eml(ln(x), exp(y)) ─────────────────────────────────
    x_pos = rng.uniform(0.01, 10, 1000)
    y     = rng.uniform(-5, 5, 1000)
    v.verificar(
        "x-y = eml(ln(x), exp(y))",
        eml_sub(x_pos, y),
        x_pos - y
    )

    # ── Prop 3.5: x*y = exp(ln(x) + ln(y)) ───────────────────────────────────
    x_pos = rng.uniform(0.01, 10, 1000)
    y_pos = rng.uniform(0.01, 10, 1000)
    v.verificar(
        "x*y = exp(ln(x) + ln(y))",
        eml_mul(x_pos, y_pos),
        x_pos * y_pos
    )

    # ── Prop 3.6: x/y = exp(ln(x) - ln(y)) ───────────────────────────────────
    v.verificar(
        "x/y = exp(ln(x) - ln(y))",
        eml_div(x_pos, y_pos),
        x_pos / y_pos
    )

    # ── Números de Catalan: C(n) = C(2n,n)/(n+1) ─────────────────────────────
    print("\n" + "="*65)
    print("  NÚMEROS DE CATALAN — Árboles EML por profundidad")
    print("="*65)
    print(f"  {'n':<6} {'C_n':<12} {'Árb. EML (nodos internos = n)'}")
    print("-"*65)
    from math import comb
    for n in range(8):
        cn = comb(2*n, n) // (n + 1)
        print(f"  {n:<6} {cn:<12} árboles EML distintos con {n} nodos eml")
    print("="*65 + "\n")

    # ── Reporte final ─────────────────────────────────────────────────────────
    v.reporte()

    # ── Demostración de NO-conmutatividad ─────────────────────────────────────
    print("DEMOSTRACIÓN NO-CONMUTATIVIDAD:")
    a, b = 1.0, 2.0
    print(f"  eml({a}, {b}) = {eml(a,b):.6f}")
    print(f"  eml({b}, {a}) = {eml(b,a):.6f}")
    print(f"  Son iguales: {np.isclose(eml(a,b), eml(b,a))}\n")

    # ── Demostración de NO-asociatividad ──────────────────────────────────────
    print("DEMOSTRACIÓN NO-ASOCIATIVIDAD:")
    a = b = c = 1.0
    izq = eml(eml(a, b), c)
    der = eml(a, eml(b, c))
    print(f"  eml(eml(1,1), 1) = {izq:.6f}")
    print(f"  eml(1, eml(1,1)) = {der:.6f}")
    print(f"  Son iguales: {np.isclose(izq, der)}\n")


if __name__ == "__main__":
    main()
