import cn_MetTrap as mt
import numpy as np

# Escrever aqui a funcao (integranda)
def f(t): return np.exp(np.cos(t))

# Parametros
a = 0
erro = 0.001
M = np.e      # majorante de |f''|, demonstrado no relatorio
X = np.arange(0, 9) * np.pi / 10   # 0, pi/10, ..., 8pi/10

tabela = []
for x in X:
    if x == 0:                     # g(0) = 0
        tabela.append([0.0, 0.0, 0, 0.0, 0.0])
        continue
    # M x^3 / (12 n^2) <= erro  =>  n >= raiz(...)
    n = int(np.ceil(np.sqrt(M * x**3 / (12 * erro))))
    intmt = mt.MT(f, a, float(x), n)
    R = intmt.calcularIntMT()
    tabela.append([x, M, n, M * x**3 / (12 * n**2), R])
    print(round(x, 4), round(M, 4), n, R)

# Se quiser guardar o resultado num ficheiro excel

from openpyxl import Workbook

wb = Workbook()
ws = wb.active
fname = 'II_Trapezios.xlsx'      # Ficheiro de output (excel)

designacao = ['x', 'M', 'n', 'majorante erro', 'g(x)']
ws.append(designacao)
for linha in tabela:
    ws.append([float(v) for v in linha])

wb.save(fname)
