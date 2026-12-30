import numpy as np
import cn_EdRK4 as EDO

def f(t, y): return (t + y) * np.sin(t * y)
# 20 passos de 0.1: t = 0, 0.1, ..., 2
t0, y0, h, n = 0, 5, 0.1, 20

ed = EDO.edoRK4(f, t0, y0, h, n)
R = ed.EdRK4()

if R.size != 0:
    print(np.round(R, 4))

    # Verificacao: com metade do passo (h = 0.05, 40 passos)
    R2 = EDO.edoRK4(f, 0, 5, 0.05, 40).EdRK4()
    print('y(2) com h = 0.05:', R2[-1, 6])
    # maior diferenca nos 21 pontos da tabela
    dif = np.abs(R[:, 6] - R2[::2, 6])
    print('maior diferenca:', dif.max(),
          'em t =', R[dif.argmax(), 5])

# Se quiser guardar o resultado num ficheiro excel

    from openpyxl import Workbook

    wb = Workbook()
    ws = wb.active
    fname = 'III_RK4.xlsx'      # Ficheiro de output (excel)

    designacao = ['i', 'k1', 'k2', 'k3', 'k4', 'ti', 'yi']

    ws.append(designacao)
    # Transformar np.ndarray em list
    for linha in R.tolist():
        ws.append(linha)        # (ver o append do openpyxl)

    wb.save(fname)
