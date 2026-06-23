# EML como Operador de Sheffer Continuo
### Análisis Formal de Universalidad

> **Proyecto Final — Matemáticas Discretas II**  
> Universidad Nacional de Colombia · Junio 2026

---

## ¿Qué es este proyecto?

Este proyecto analiza formalmente el operador **EML** (Exp-Minus-Log):

```
eml(x, y) = exp(x) − ln(y)
```

Este único operador binario, junto con la constante `1`, es capaz de generar **todas las funciones elementales**: exponencial, logaritmo, suma, multiplicación, división, seno, coseno y sus inversas.

Es el análogo continuo de la compuerta **NAND** en lógica booleana: así como NAND genera toda la lógica booleana, EML genera toda la matemática elemental.

---

## Estructura del repositorio

```
eml-sheffer/
├── README.md                  ← Este archivo
├── verificacion_eml.py        ← Script de verificación numérica
├── reporte/
│   ├── Reporte_EML.pdf        ← Reporte técnico (PDF)
│   └── Reporte_EML.docx       ← Reporte técnico (Word)
└── presentacion/
    └── EML_Propuesta.pptx     ← Presentación de propuesta
```

---

## Contenido del proyecto

### 1. Demostraciones formales

Derivación algebraica paso a paso de las funciones elementales desde `eml` y la constante `1`:

| Función | Forma EML | Proposición |
|---------|-----------|-------------|
| `e` | `eml(1, 1)` | 3.1 |
| `exp(x)` | `eml(x, 1)` | 3.2 |
| `ln(x)` | `eml(1, eml(eml(1, x), 1))` | 3.3 |
| `x − y` | `eml(ln(x), exp(y))` | 3.4 |
| `x × y` | `exp(ln(x) + ln(y))` | 3.5 |
| `x / y` | `exp(ln(x) − ln(y))` | 3.6 |
| `sin(x)` | vía fórmula de Euler `e^(ix)` | 3.7 |
| `cos(x)` | vía fórmula de Euler `e^(ix)` | 3.7 |

### 2. Análisis algebraico

Demostración formal de las propiedades del operador EML:

- **No conmutativo**: `eml(1,2) ≈ 2.025 ≠ eml(2,1) ≈ 7.389`
- **No asociativo**: `eml(eml(1,1),1) ≈ 15.15 ≠ eml(1,eml(1,1)) ≈ 1.718`
- **Elemento neutro derecho parcial**: `eml(x,1) = exp(x)` — la constante `1` neutraliza el término logarítmico via `ln(1) = 0`
- **Conexión con clones funcionales**: EML genera el clon de las funciones elementales

### 3. Gramática formal y números de Catalan

La gramática de todas las expresiones EML válidas es:

```
S  →  1  |  eml(S, S)
```

Esta gramática libre de contexto genera exactamente los **árboles binarios completos**, contados por los **números de Catalan**:

| n | C_n | Árboles EML con n nodos internos |
|---|-----|----------------------------------|
| 0 | 1   | 1 |
| 1 | 1   | 1 |
| 2 | 2   | 2 |
| 3 | 5   | 5 |
| 4 | 14  | 14 |
| 5 | 42  | 42 |
| 6 | 132 | 132 |

El espacio de búsqueda crece como `O(4^n / n^(3/2))`, lo que explica por qué la búsqueda de fórmulas EML mínimas es computacionalmente costosa para funciones como `sin(x)` (>50 nodos).

### 4. Comparación AST vs EML

Métrica de complejidad: `C(f) = nodos_EML(f) / nodos_AST(f)`

| Función | Nodos AST | Nodos EML | C(f) |
|---------|-----------|-----------|------|
| `exp(x)` | 1 | 1 | 1.0 |
| `ln(x)` | 1 | 5 | 5.0 |
| `x − y` | 3 | 11 | 3.7 |
| `x + y` | 3 | 19 | 6.3 |
| `x × y` | 3 | 17 | 5.7 |
| `-x` | 2 | 15 | 7.5 |
| `sin(x)` | 2 | >50 | >25.0 |

---

## Instalación y uso

### Requisitos

```bash
Python 3.8+
numpy
```

### Instalación

```bash
git clone https://github.com/tu-usuario/eml-sheffer.git
cd eml-sheffer
pip install numpy
```

### Ejecutar verificación numérica

```bash
python verificacion_eml.py
```

**Salida esperada:**

```
=================================================================
  VERIFICACIÓN NUMÉRICA — IDENTIDADES EML
  Matemáticas Discretas II · UNAL 2026
=================================================================
  Identidad                                     Error máx  Estado
-----------------------------------------------------------------
  e = eml(1, 1)                                  0.00e+00  ✓ OK
  exp(x) = eml(x, 1)                             0.00e+00  ✓ OK
  ln(x) = eml(1, eml(eml(1,x), 1))               4.44e-16  ✓ OK
  x-y = eml(ln(x), exp(y))                       3.55e-15  ✓ OK
  x*y = exp(ln(x) + ln(y))                       7.11e-14  ✓ OK
  x/y = exp(ln(x) - ln(y))                       1.14e-13  ✓ OK
-----------------------------------------------------------------
  Resultado: 6/6 identidades verificadas correctamente
=================================================================
```

---

## Uso del operador EML en Python

```python
import numpy as np

def eml(x, y):
    """Operador EML: eml(x, y) = exp(x) - ln(y)"""
    return np.exp(x) - np.log(y)

# Constante e
e = eml(1, 1)
print(f"e = {e}")           # 2.718281828...

# Exponencial
x = 3.0
print(f"exp(3) = {eml(x, 1)}")     # 20.085...

# Logaritmo natural
x = 5.0
print(f"ln(5) = {eml(1, eml(eml(1, x), 1))}")   # 1.6094...

# Resta
x, y = 7.0, 3.0
print(f"7 - 3 = {eml(np.log(x), np.exp(y))}")   # 4.0

# Multiplicación
x, y = 4.0, 5.0
print(f"4 * 5 = {np.exp(np.log(x) + np.log(y))}")  # 20.0
```

---

## Referencias

1. **Odrzywolek, A. (2026).** All elementary functions from a single operator. *arXiv:2603.21852v2 [cs.SC]*. https://arxiv.org/abs/2603.21852

2. **Sheffer, H. M. (1913).** A set of five independent postulates for Boolean algebras. *Trans. Amer. Math. Soc.*, 14(4):481–488.

3. **OxiEML** — Implementación en Rust del compilador EML. https://github.com/cool-japan/oxieml

4. **SymbolicRegressionPackage** — Paquete Mathematica del autor del paper. https://github.com/VA00/SymbolicRegressionPackage

5. **Stanley, R. P. (2015).** *Catalan Numbers*. Cambridge University Press.

---

## Conexión con Matemáticas Discretas II

Este proyecto conecta directamente con los siguientes temas del curso:

- **Árboles binarios** — toda expresión EML es un árbol binario completo
- **Gramáticas formales** — `S → 1 | eml(S,S)` es una gramática libre de contexto
- **Combinatoria** — los números de Catalan cuentan los árboles EML
- **Operadores universales** — analogía formal con compuertas lógicas (NAND)
- **Complejidad algorítmica** — análisis del espacio de búsqueda `O(4^n/n^(3/2))`

---

*Proyecto individual — Ingeniería de Sistemas y Computación — UNAL 2026*
