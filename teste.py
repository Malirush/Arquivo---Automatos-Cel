import unittest
import numpy as np
from simulacao import passo

class Regras(unittest.TestCase):
    def test_ordem(self):
        x=np.zeros((5,5),int)
        x[2,2]=1
        u=np.zeros_like(x,float)
        for antes,novos in [(True,0),(False,8)]:
            y=passo(x,u,u,.6,antes)
            self.assertEqual(y[2,2],3)
            self.assertEqual((y==1).sum(),novos)
            self.assertEqual(y[0,0],0)

    def test_borda_e_absorcao(self):
        x=np.zeros((4,4),int)
        x[0,:3]=1,2,3
        u=np.zeros_like(x,float)
        y=passo(x,u,u,0)
        self.assertEqual((y==1).sum(),2)
        self.assertEqual(list(y[0]),[2,2,3,0])
        self.assertTrue((y[-1]==0).all())

if __name__=='__main__':
    unittest.main()
