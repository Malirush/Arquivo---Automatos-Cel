"""Autômato probabilístico com atualização simultânea e bordas abertas."""
from pathlib import Path
import csv
import numpy as np
from scipy.ndimage import convolve

K = np.ones((3,3), dtype=int)
K[1,1] = 0
CENARIOS = [-1,0,5,10,15,20,25,30]
OUT = Path(__file__).resolve().parent / 'resultados'

def passo(x,u,v,q,antes=True):
    # 0 sem contato, 1 compartilha, 2 desconfiou, 3 corrigido
    emissores = (x==1) & (v>=q) if antes else (x==1)
    n = convolve(emissores.astype(int), K, mode='constant', cval=0)
    novos = (x==0) & (n>0)
    y = x.copy()
    y[novos] = 2
    y[novos & (u < 1-.69**n)] = 1
    y[(x==1) & (u<.35)] = 2
    y[(x==1) & (v<q)] = 3
    return y

def rodar(seed, lado=61, passos=80, antes=True):
    rng = np.random.default_rng(seed)
    x = np.zeros((lado,lado),int)
    x[lado//2,lado//2] = 1
    estados = [x.copy() for _ in CENARIOS]
    for t in range(passos+1):
        u,v = rng.random((2,lado,lado))
        for i,d in enumerate(CENARIOS):
            a = estados[i]
            yield (seed,d,t,*np.bincount(a.ravel(),minlength=4))
            if t<passos and (a==1).any():
                estados[i] = passo(a,u,v,.60 if d>=0 and d<=t<d+8 else 0,antes)

if __name__=='__main__':
    OUT.mkdir(exist_ok=True)
    import sys
    antes = "--depois" not in sys.argv
    with (OUT/('series.csv' if antes else 'series_depois.csv')).open('w',newline='') as f:
        w = csv.writer(f)
        w.writerow('semente inicio turno sem_contato ativos desconfiados corrigidos'.split())
        for s in range(100):
            w.writerows(rodar(s, antes=antes))
