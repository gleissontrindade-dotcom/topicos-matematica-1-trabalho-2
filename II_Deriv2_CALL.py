import cn_Deriv2 as d2
import numpy as np
from openpyxl import load_workbook

# Escrever aqui a tabela com os
# valores da funcao g (lidos do Excel da alinea a)

wb_a = load_workbook('II_Trapezios.xlsx')
linhas = list(wb_a.active.values)[1:]
g = np.array([linha[4] for linha in linhas])

Der = d2.Deriv2(g, 0, np.pi/10)
R = Der.calcularDerivada()

if R.size != 0:
    print(R)

    # alinea c): valores exatos
    # (teorema fundamental do calculo)
    x = R[0]
    g1 = np.exp(np.cos(x))               # g'(x)
    g2 = -np.sin(x) * np.exp(np.cos(x))  # g''(x)
    R = np.vstack((R, g1, g2))

    # Se quiser guardar o resultado num ficheiro excel

    from openpyxl import Workbook

    wb = Workbook()
    ws = wb.active
    fname = 'II_Derivadas.xlsx'  # Ficheiro de output

    # Transformar np.ndarray em list
    for linha in R.tolist():
        ws.append(linha)        # (ver o append do openpyxl)

    designacao = ['x', 'g(x)', "g'(x) num", "g''(x) num",
                  "g'(x) exata", "g''(x) exata"]

# Deslocar uma coluna para a direita
# e escrever os labels na primeira

    ws.insert_cols(1)
    for i, val in enumerate(designacao, start=1):
        ws.cell(row=i, column=1, value=val)

    wb.save(fname)
