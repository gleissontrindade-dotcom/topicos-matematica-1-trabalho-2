import numpy as np

class edoRK4():
    ex_str = 'Vou Abandonar'
    ex_flg = True
    def __init__(self, Af, At0, Ay0, Ah, An):

        edoRK4.ex_flg = True

        self.f  = Af      
        self.t0 = At0
        self.y0 = Ay0
        self.h  = Ah
        self.n  = An


    @property
    def f(self):
        return self._f
    @f.setter
    def f(self, Af):
        if callable(Af): self._f = Af
        else:
            edoRK4.ex_flg = False
            self._f = 0          # atribui ficticiamente um valor
            print('f deveria ser uma funcao.\n%s' %(edoRK4.ex_str))

        
    @property
    def t0(self):
        return self._t0
    @t0.setter
    def t0(self, At0):
        if (type(At0) == float): self._t0 = At0
        elif (type(At0) == int): self._t0 = float(At0)
        else:
            print('t0 deveria ser numero.\n%s' %(edoRK4.ex_str))
            self._t0 = 0          # atribui ficticiamente um valor
            edoRK4.ex_flg = False

    @property
    def y0(self):
        return self._y0
    @y0.setter
    def y0(self, Ay0):
        if (type(Ay0) == float): self._y0 = Ay0
        elif (type(Ay0) == int): self._y0 = float(Ay0)
        else:
            print('y0 deveria ser numero.\n%s' %(edoRK4.ex_str))
            self._y0 = 0          # atribui ficticiamente um valor
            edoRK4.ex_flg = False


    @property
    def h(self):
        return self._h

    @h.setter
    def h(self, Ah):
        if (type(Ah) == float): self._h = Ah
        elif (type(Ah) == int): self._h = float(Ah)
        else:
            print('h deve ser numero.\n%s' %(edoRK4.ex_str))
            self._h = 0          # atribui ficticiamente um valor
            edoRK4.ex_flg = False 
        if self._h <= 0:
            print('h deve ser numero positivo.\n%s' %(edoRK4.ex_str))
            edoRK4.ex_flg = False

    @property
    def n(self):
        return self._n
    @n.setter
    def n(self, An):
        if (type(An) != int):
            self._n = 0          # atribui ficticiamente um valor
            edoRK4.ex_flg = False
            print('n deveria ser um inteiro.\n%s' %(edoRK4.ex_str))
        elif An <= 0:
            self._n = 0          # atribui ficticiamente um valor
            edoRK4.ex_flg = False
            print('n deveria ser positivo.\n%s' %(edoRK4.ex_str))
        else: self._n = An


    def EdRK4(self):
        
        if edoRK4.ex_flg == False:
            print('Foi detetado um problema com os parametros; corrija')
            return np.array([])

        f, t0, y0, h, n = self.f, self.t0, self.y0, self.h, self.n        
        U = np.zeros((n+1,7))
        h2, h6 = h/2, h/6
        
        for i in np.arange(n+1):
            k1 = f(t0, y0)
            k2 = f(t0+h2, y0 + h2 * k1)
            k3 = f(t0+h2, y0 + h2 * k2)
            k4 = f(t0+h, y0 + h * k3)
            K = np.array([k1,k2,k3,k4])            
            U[i] = np.concatenate((np.array([i]), K, np.array([t0, y0])))  
            K = h6 * np.array([k1, 2*k2, 2*k3, k4])
            y0 += np.sum(K)
            t0 += h
        return U


 

