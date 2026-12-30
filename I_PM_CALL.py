import cn_MetPM as mpm
import numpy as np

# Escrever aqui a funcao
def f(x): return np.arctan(np.log(x))

# Parametros
a, b = 1, np.e
n = 15

intmpm = mpm.MPM(f, a, b, n)
R = intmpm.calcularIntMPM()
print(n, R)

# Verificacao: com muitos subintervalos o valor quase nao muda
print(1000, mpm.MPM(f, a, b, 1000).calcularIntMPM())

# Para a alinea e): f em alguns pontos e o integral
# de f em [1, 2] e em [2, e] (n = 1000)
print('f(1.5), f(2), f(e):', f(1.5), f(2.0), f(np.e))
print('[1,2]:', mpm.MPM(f, 1, 2, 1000).calcularIntMPM())
print('[2,e]:', mpm.MPM(f, 2, np.e, 1000).calcularIntMPM())

# Se quiser guardar o resultado num ficheiro excel
# (pontos medios m_i, f(m_i) e o valor do integral)

from openpyxl import Workbook

dx = (b - a) / n
# os mesmos pontos usados na classe MPM
m = np.linspace(a, b - dx, n) + dx/2

wb = Workbook()
ws = wb.active
fname = 'I_PontoMedio.xlsx'      # Ficheiro de output (excel)

designacao = ['i', 'm_i', 'f(m_i)']
ws.append(designacao)
for i in range(n):
    ws.append([i+1, m[i], f(m[i])])
ws.append(['dx', dx, ''])
ws.append(['Integral', R, ''])

wb.save(fname)
