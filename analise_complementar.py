# analise_complementar.py - Apendice B (Grupo 4)
# Usa so as rotinas dos docentes e os Excel ja gravados
import numpy as np
import cn_MetTrap as mt
import cn_Deriv2 as d2
import cn_EdRK4 as EDO
from openpyxl import load_workbook

T = list(load_workbook('II_Trapezios.xlsx').active.values)
g = np.array([linha[4] for linha in T[1:]])
h = np.pi/10
x = np.arange(9) * h
g1 = np.exp(np.cos(x))                # g'(x) exata
g2 = -np.sin(x) * np.exp(np.cos(x))   # g''(x) exata

# ---------- 1) Extremos com formulas de 2.a ordem
def extremos(g):
    return np.array([
        (-3*g[0] + 4*g[1] - g[2]) / (2*h),
        (3*g[8] - 4*g[7] + g[6]) / (2*h),
        (2*g[0] - 5*g[1] + 4*g[2] - g[3]) / h**2,
        (2*g[8] - 5*g[7] + 4*g[6] - g[5]) / h**2])
exato = np.array([g1[0], g1[8], g2[0], g2[8]])
print('extremos:', extremos(g))
print('erros:', np.abs(extremos(g) - exato))

# ---------- 2) Parte do erro que vem dos trapezios
def f(t): return np.exp(np.cos(t))
# g quase exata, com 5000 trapezios
gp = [0]
for v in x[1:]:
    gp.append(mt.MT(f, 0, float(v), 5000).calcularIntMT())
gp = np.array(gp)
print('erros nos extremos com gp:',
      np.abs(extremos(gp) - exato))
A = d2.Deriv2(g, 0, h).calcularDerivada()
B = d2.Deriv2(gp, 0, h).calcularDerivada()
for k, ex in ((2, g1), (3, g2)):
    trap = np.abs(A[k] - B[k])[1:8]
    form = np.abs(B[k] - ex)[1:8]
    print('trapezios:', trap.max(), 'formula:', form.max())

# ---------- 3) Grupo III: Richardson e maximo de y
def F(t, y): return (t + y) * np.sin(t * y)
y1 = EDO.edoRK4(F, 0, 5, 0.1, 20).EdRK4()[-1, 6]
y2 = EDO.edoRK4(F, 0, 5, 0.05, 40).EdRK4()[-1, 6]
print('Richardson y(2):', y2 + (y2 - y1)/15)
R = EDO.edoRK4(F, 0, 5, 0.001, 2000).EdRK4()
i = R[:, 6].argmax()
print('maximo: t =', R[i, 5], 'y =', R[i, 6])
