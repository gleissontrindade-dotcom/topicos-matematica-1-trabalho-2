import numpy as np

class MT():
    ex_str = 'Vou Abandonar'
    ex_flg = True
    def __init__(self, Af, Aa, Ab, An = 10):

        MT.ex_flg = True
        
        self.f = Af
        self.a = Aa
        self.b = Ab
        self.n = An

    @property
    def f(self):
        return self._f
    @f.setter
    def f(self, Af):       
        if callable(Af): self._f = Af
        else:
            print('f deve ser uma funcao.\n%s' %(MT.ex_str))
            MT.ex_flg = False
            
    @property
    def a(self):
        return self._a
    @a.setter
    def a(self, Aa):
        if (type(Aa) == float): self._a = Aa
        elif (type(Aa) == int): self._a = float(Aa)
        else:
            print('O limite inferior deve ser um numero.\n%s' %(MT.ex_str))
            MT.ex_flg = False

    @property
    def b(self):
        return self._b
    @b.setter
    def b(self, Ab):
        if (type(Ab) == float): self._b = Ab
        elif (type(Ab) == int): self._b = float(Ab)
        else:
            print('O limite superior deve ser um numero.\n%s' %(MT.ex_str))
            MT.ex_flg = False

    @property
    def n(self):
        return self._n
    @n.setter
    def n(self, An):       
        if (type(An) == int): self._n = An
        else:
            print('O no. de subintervalos deve ser um inteiro.\n%s' %(MT.ex_str))           
            MT.ex_flg = False

    def checkBASICS(self):
        if MT.ex_flg == False: return
        
        if (np.less_equal(self.b,self.a)):
            print('Limite superior deve ser < limite inferior\n%s' %(MT.ex_str))
            MT.ex_flg = False
            return
        
        if (np.less_equal(self.n, 0)):
            print('Numero de iteracoes deve ser >=0 .\n%s' %(MT.ex_str))
            MT.ex_flg = False
            return
       
    def calcularIntMT(self):
        MT.checkBASICS(self)
        if MT.ex_flg == False:
            print('Foi detetado um problema com os parametros; corrija')
            return[]

        n = float(self.n)       
        dx = (self.b - self.a) / n        
        x = np.arange(self.a+dx, self.b, dx)
        if len(x) >= self.n: x = x[0:len(x)-1]        
        return dx * (sum(self.f(x)) + ((self.f(self.a)+self.f(self.b))/2.))

