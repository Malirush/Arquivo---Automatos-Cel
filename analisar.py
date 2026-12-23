import sys
depois = '--depois' in sys.argv
from simulacao import OUT, CENARIOS
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
a=np.loadtxt(OUT/('series_depois.csv' if depois else 'series.csv'),delimiter=',',skiprows=1,dtype=int).reshape(100,81,8,7)
assert (a[:,:,:,3:].sum(-1)==3721).all()
assert (np.diff(a[:,:,:,3],axis=1)<=0).all()
f=3721-a[:,-1,:,3]
delta=f[:,[0]]-f
tabela=np.column_stack([CENARIOS,f.mean(0),np.median(f,0),delta.mean(0),delta.std(0,ddof=1)/10,a[:,-1,:,4].mean(0),a[:,-1,:,6].mean(0)])
np.savetxt(OUT/('depois.csv' if depois else 'resumo.csv'),tabela,fmt='%.3f',delimiter=',',header='inicio,alcance_medio,mediana,reducao_media,erro_padrao_pareado,ativos_finais,corrigidos',comments='')
print(tabela.round(2))
if depois:
    base=np.loadtxt(OUT/'series.csv',delimiter=',',skiprows=1,dtype=int).reshape(a.shape)
    assert (a[:,:,:,3]==base[:,:,0:1,3]).all()
    sys.exit(0)
fig,ax=plt.subplots(figsize=(8,3.4))
for i,c in [(0,'#374357'),(1,'#087970'),(3,'#cc5125'),(5,'#72539e')]:
    ax.plot(a[0,:,i,2],3721-a[:,:,i,3].mean(0),lw=2.5,color=c,label='Sem checagem' if not i else 'Início em '+str(CENARIOS[i]))
ax.spines[['top','right','left']].set_visible(False)
ax.grid(axis='y',alpha=.25)
ax.set(xlabel='Rodada',ylabel='Pessoas alcançadas em média',xlim=(0,80),ylim=(0,None))
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(OUT/'alcance.png',dpi=200)
