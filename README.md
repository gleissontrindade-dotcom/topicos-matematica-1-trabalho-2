# ∫ Integração, derivação numérica e equações diferenciais em Python

**Tópicos de Matemática I** · Licenciatura em Ciência de Dados (pós-laboral) · Iscte · 2026/27
2.º trabalho de grupo — *Cálculo numérico* · Nota: a aguardar

![Python](https://img.shields.io/badge/python-3670A0?style=flat&logo=python&logoColor=ffdd54)
![NumPy](https://img.shields.io/badge/numpy-013243?style=flat&logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/matplotlib-11557c?style=flat)
![openpyxl](https://img.shields.io/badge/openpyxl-217346?style=flat&logo=microsoftexcel&logoColor=white)

## O que foi feito

**Grupo I — integração numérica e Taylor:** $f(x) = \arctan(\ln x)$ em $]1, e[$

- **Ponto médio** com $n = 15$: $\int_1^e f(x)\,dx \approx 0{,}864656$, com majorante do erro $(e-1)^3/5400 \approx 0{,}00094$.
- **Polinómio de Taylor de grau 4** em $a = 1$: $p_4(x) = (x-1) - \frac{(x-1)^2}{2} + \frac{(x-1)^4}{4}$, cujo integral dá $\approx 1{,}3796$.
- Comparação: o Taylor afasta-se muito de $f$ longe de $x = 1$, por isso o integral de $p_4$ fica cerca de 0,5 acima.

**Grupo II — trapézios e derivação numérica:** $g(x) = \int_0^x e^{\cos t}\,dt$

- **Regra dos trapézios** com o número de subintervalos calculado automaticamente para erro ≤ 0,001 em cada intervalo: $n$ = 3, 8, 14, 22, 30, 39, 50, 60.
- **1.ª e 2.ª derivadas** por diferenças divididas de 2.ª ordem, comparadas com os valores exatos do teorema fundamental do cálculo.

**Grupo III — equação diferencial com Runge-Kutta 4**

- $\dfrac{dy}{dt} = (t+y)\sin(ty)$, com $y(0) = 5$ e $h = 0{,}1$: $y(2) \approx 1{,}7153$.

## Resultados

| Ponto médio e Taylor | Derivadas numéricas vs exatas |
|---|---|
| ![Figura 2](Figura_2.png) | ![Figura 3](Figura_3.png) |

![Figura 4 — RK4](Figura_4.png)

## Como correr

```bash
pip install numpy matplotlib openpyxl
python I_PM_CALL.py
python II_Trap_CALL.py
python II_Deriv2_CALL.py      # lê o Excel criado pelo II_Trap_CALL.py
python III_RK4_CALL.py
python graficos_trabalho2.py  # gera as Figuras 1 a 4
python analise_complementar.py  # opcional: análise extra dos erros
```

Cada `*_CALL.py` grava as iterações num ficheiro Excel. Todos os ficheiros têm de estar na mesma pasta.

## Estrutura

| Ficheiro | O que faz |
|---|---|
| `cn_MetPM.py`, `cn_MetTrap.py`, `cn_Deriv2.py`, `cn_EdRK4.py` | Rotinas de cálculo numérico **fornecidas pelos docentes da UC**, sem alterações |
| `*_CALL.py` | Aplicação das rotinas a cada grupo, com o cálculo de *n*, os valores exatos e a exportação para Excel |
| `graficos_trabalho2.py` | Lê os Excel e desenha as figuras |
| `analise_complementar.py` | Contas extra sobre os erros |

## Equipa

Grupo 4 · Turma CD-PL-A1 — Duarte Tavares Alexandre, Gleisson Trindade, Pedro Moás Valente e Rafael Pereira Domingues.
Docente: Prof. Alberto López Martín.

Ver também o [1.º trabalho](https://github.com/gleissontrindade-dotcom/topicos-matematica-1).
