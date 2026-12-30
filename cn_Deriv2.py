import numpy as np

class Deriv2():

    ex_str = 'Vou Abandonar'
    ex_flg = True
    
    def __init__(self, AT, Ainicio, Ah):

        Deriv2.ex_flg = True

        self.T = AT      
        self.inicio = Ainicio
        self.h = Ah

        
    @property
    def T(self):
        return self._T
    @T.setter
    def T(self, AT):
        self._T = []
        if isinstance(AT, np.ndarray) == False:
            print('Enviar um tabela com os valores da funcao.\n%s' %(Deriv2.ex_str))
            Deriv2.ex_flg = False
        else:
            if AT.ndim != 1:
                print('Enviar apenas valores da funcao na primeira linha.\n%s' %(Deriv2.ex_str))
                Deriv2.ex_flg = False
            elif AT.shape[0] < 3:
                print('Enviar pelo menos 3 valores da funcao na primeira linha.\n%s' %(Deriv2.ex_str))
                Deriv2.ex_flg = False
            else: self._T = AT

    @property
    def inicio(self):
        return self._inicio

    @inicio.setter
    def inicio(self, Ainicio):
        if (type(Ainicio) == float): self._inicio = Ainicio
        elif (type(Ainicio) == int): self._inicio = float(Ainicio)
        else:
            print('O valor inicial deve ser numero.\n%s' %(Deriv2.ex_str))
            Deriv2.ex_flg = False
            self._inicio = 0.0 # Atribui um valor que nada serve


    @property
    def h(self):
        return self._h
    @h.setter
    def h(self, Ah):
        if ((type(Ah) == float) | (type(Ah) == int)):
            Ah = float(Ah)
            if Ah <= 0:
                self._h = 0.0
                print('O incremento h deve ser > 0.\n%s' %(Deriv2.ex_str))
                Deriv2.ex_flg = False
            else:
                self._h = Ah
        else:
                self._h = 0.0
                print('O incremento h deve ser numero > 0.\n%s' %(Deriv2.ex_str))
                Deriv2.ex_flg = False
                

    def calcularDerivada(self):
        if Deriv2.ex_flg == False:
            print('Foi detetado um problema com os parametros; corrija')
            return np.array([])

        inicio, h = self.inicio, self.h
        nelem = self.T.shape[0]
        Ta = np.linspace(inicio, (nelem-1)*h+inicio, num=nelem)
        T = np.vstack((Ta, self.T))

        # Primeira derivada
        Ta = np.zeros((2,nelem))
        h2, hh = 2*h, h*h
        
        for i, val in enumerate(self.T):
            if i == 0:
                Ta[0,i] = (T[1,i+1] - T[1,i]) / h
            elif i == nelem-1:                          # Ultimo valor da cadeia; executa
                Ta[0,i] = (T[1, -1] - T[1, -2]) / h     # apenas uma vez, quer para a 1ª quer 
                Ta[1,-1] = (Ta[0, -1] - Ta[0, -2]) / h  # para a 2ª derivada
            else:
                Ta[0,i] = (T[1, i+1] - T[1, i-1]) / h2
                Ta[1,i] = (T[1, i+1] - 2*T[1, i] + T[1, i-1]) / hh

        Ta[1,0] = (Ta[0,1] - Ta[0,0]) / h           # Precisamos dos valores da primeira derivada
                                                    # para calcular o primeiro valor da 2ª derivada
        T = np.vstack((T, Ta))                       

        return T

