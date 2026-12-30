# graficos_trabalho2.py - figuras do 2.o Trabalho (Grupo 4)
# Antes de correr:
#   1) pip install numpy matplotlib openpyxl  (so uma vez)
#   2) correr os ficheiros _CALL (criam os Excel)
# Os resultados numericos sao lidos dos Excel.
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from openpyxl import load_workbook

def ler_excel(nome):
    return list(load_workbook(nome).active.values)

# Tamanhos em cm, iguais aos do relatorio, com letra 9
cm = 1/2.54
plt.rcParams.update({'font.size': 9, 'axes.titlesize': 9,
                     'legend.fontsize': 8})

# ---------- Numeros com virgula nos eixos
virgula = FuncFormatter(
    lambda v, p: ('%g' % round(v, 6)).replace('.', ','))
def eixos(ax):
    ax.xaxis.set_major_formatter(virgula)
    ax.yaxis.set_major_formatter(virgula)
    ax.grid(alpha=0.3)

def f(x):  return np.arctan(np.log(x))
def p4(x): return (x-1) - (x-1)**2/2 + (x-1)**4/4
e = np.e

# ===== FIGURA 1 - f em ]1, e[ (Grupo I a)
x = np.linspace(1, e, 400)
fig, ax = plt.subplots(figsize=(15.7*cm, 6*cm))
# a linha para antes dos extremos (intervalo aberto)
ax.plot(x[3:-3], f(x[3:-3]), 'b',
        label='f(x) = arctan(ln x)')
ax.plot([1, e], [f(1), f(e)], 'o', mfc='white', mec='b',
        label='extremos (não incluídos)')
ax.axhline(np.pi/4, color='gray', ls='--', lw=1,
           label='y = π/4')
ax.set_xlabel('x')
ax.set_ylabel('f(x)')
ax.set_title('f(x) = arctan(ln x) em ]1, e[')
eixos(ax)
ax.set_xticks([1, 1.25, 1.5, 1.75, 2, 2.25, 2.5, e])
ax.set_xticklabels(['1', '1,25', '1,5', '1,75', '2',
                    '2,25', '2,5', 'e'])
ax.legend(loc='lower right')
fig.tight_layout(pad=0.4)
fig.savefig('Figura_1.png', dpi=300)
plt.close(fig)

# ===== FIGURA 2 - Ponto medio e Taylor
#       (Grupo I b, c, e)
T = ler_excel('I_PontoMedio.xlsx')
m  = [l[1] for l in T[1:16]]
fm = [l[2] for l in T[1:16]]
dx = T[16][1]
I_pm = T[17][1]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(15.7*cm, 6.2*cm))
a1.fill_between(x, f(x), color='lightblue', alpha=0.6,
                label='área = integral')
for mi, fi in zip(m, fm):
    a1.bar(mi, fi, width=dx, fill=False, edgecolor='r',
           lw=0.8)
a1.plot(m, fm, 'r.', label=r'$f(m_i)$')
a1.plot(x, f(x), 'b', label='f')
a1.set_title('(a) Ponto médio: %s'
             % ('%.6f' % I_pm).replace('.', ','))
a1.set_xlabel('x')
a1.set_ylabel('y')
eixos(a1)
a1.legend(loc='lower right', framealpha=1)
a2.plot(x, f(x), 'b', label='f(x)')
a2.plot(x, p4(x), 'r--', label='p4(x)')
a2.axvline(2, color='gray', ls=':', lw=1, label='x = 2')
a2.set_xlabel('x')
a2.set_ylabel('y')
a2.set_title('(b) f e o polinómio de Taylor p4')
eixos(a2)
a2.legend(loc='upper left')
fig.tight_layout(pad=0.4)
fig.savefig('Figura_2.png', dpi=300)
plt.close(fig)

# ===== FIGURA 3 - Derivadas numericas e exatas
#       (Grupo II b, c)
D = ler_excel('II_Derivadas.xlsx')
xd = list(D[0][1:])
d1n = D[2][1:]
d2n = D[3][1:]
xx = np.linspace(0, 8*np.pi/10, 400)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(15.7*cm, 5.4*cm))
a1.plot(xx, np.exp(np.cos(xx)), 'b',
        label="g'(x) exata")
a1.plot(xd, d1n, 'ro', label="g'(x) numérica")
a1.set_title("1.ª derivada")
a1.set_ylabel("g'(x)")
eixos(a1)
a1.legend()
a2.plot(xx, -np.sin(xx)*np.exp(np.cos(xx)), 'b',
        label="g''(x) exata")
a2.plot(xd, d2n, 'ro', label="g''(x) numérica")
a2.set_title("2.ª derivada")
a2.set_ylabel("g''(x)")
eixos(a2)
a2.legend(loc='upper center')
# x em multiplos de pi, como na tabela
for a in (a1, a2):
    a.set_xlabel('x')
    a.set_xticks([k*np.pi/10 for k in (0, 2, 4, 6, 8)])
    a.set_xticklabels(['0', '2π/10', '4π/10',
                       '6π/10', '8π/10'])
fig.tight_layout(pad=0.4)
fig.savefig('Figura_3.png', dpi=300)
plt.close(fig)

# ===== FIGURA 4 - y(t) por RK4 (Grupo III)
R = ler_excel('III_RK4.xlsx')[1:]
ti = [l[5] for l in R]
yi = [l[6] for l in R]
fig, ax = plt.subplots(figsize=(15.7*cm, 5.1*cm))
ax.plot(ti, yi, 'b-', lw=1)
ax.plot(ti, yi, 'ro', ms=4,
        label=r'$(t_i, y_i)$ por RK4, h = 0,1')
ax.set_xlabel('t')
ax.set_ylabel('y(t)')
ax.set_title("dy/dt = (t + y) sin(t y),  y(0) = 5")
eixos(ax)
ax.legend()
fig.tight_layout(pad=0.4)
fig.savefig('Figura_4.png', dpi=300)
plt.close(fig)

print('Pronto! Criadas Figura_1.png ... Figura_4.png')
