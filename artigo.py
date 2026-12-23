from matplotlib import get_data_path
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
for font,name in [('D','Sans'),('B','Sans-Bold'),('S','Serif')]:
    pdfmetrics.registerFont(TTFont(font,str(Path(get_data_path())/'fonts'/'ttf'/('DejaVu'+name+'.ttf'))))
c=Canvas('artigo.pdf',pagesize=A4)
title='Quanto muda o alcance de uma notícia falsa quando a checagem chega antes do repasse?'
c.setTitle(title)
ink='#172E40'
green='#026B66'
def line(x,y,t,font='D',s=9,col=ink):
    c.setFillColor(col)
    c.setFont(font,s)
    c.drawString(x,y,t)
def page(i):
    global y
    if i>1: c.showPage()
    line(48,798,'UFRPE    /    SISTEMAS DE INFORMAÇÃO                                     AUTÔMATOS CELULARES     2026.2','B',8,green)
    c.setStrokeColor(green)
    c.line(48,787,547,787)
    line(48,33,'Luis Felipe Coelho Garcia de Lima    •    Universidade Federal Rural de Pernambuco','D',8)
    line(514,33,f'{i} / 3','B',9,green)
    y=767
def p(t,f='S',s=11,l=16,g=10,color=ink):
    global y
    a=Paragraph(t,ParagraphStyle('p',fontName=f,fontSize=s,leading=l,textColor=color))
    y-=a.wrap(499,800)[1]
    a.drawOn(c,48,y)
    y-=g
def h(t): p(t,'B',14,19,6,green)
page(1)
p(title,'B',22,27)
p('Luis Felipe Coelho Garcia de Lima  •  Bacharelado em Sistemas de Informação','D',10,14,18)
h('Resumo')
p('Uma pessoa pode receber a correção de uma notícia falsa e deixar de compartilhá-la. Mas o que acontece com as pessoas que já receberam a notícia por meio dela? Para analisar essa questão, simulamos a circulação de uma mensagem entre 3.721 pessoas, variando o momento em que a checagem começava. Em 100 repetições sem intervenção, a notícia chegou, em média, a 198,82 pessoas. Quando a checagem começou na primeira rodada e antecedeu o envio, essa média caiu para 6,13. Já quando a correção ocorreu logo após o envio, o alcance permaneceu igual ao do cenário sem checagem. Essa diferença decorre da forma como cada pessoa decide se vai repassar a mensagem ao recebê-la pela primeira vez.')
h('Introdução')
p('Podemos pegar como exemplo uma mensagem enviada em um grupo de família. Minutos depois, quem enviou percebe que a informação era falsa e avisa no mesmo grupo. Nesse intervalo, um dos familiares já encaminhou a mensagem para os colegas de trabalho. Por mais que o primeiro grupo tenha recebido a correção, o que garante que ela também chegue ao segundo?')
p('Analisando cascatas de notícias no Twitter, Vosoughi, Roy e Aral observaram que as falsas se difundiram mais longe e mais rapidamente que as verdadeiras [1]. Já Brashier e colaboradores avaliaram como o momento da correção influencia o discernimento posterior entre manchetes verdadeiras e falsas [2]. Aqui nos interessa outra medida. Quantas pessoas chegam a ter contato com a mensagem até o fim da simulação?')
p('Para isso, desenvolvemos um autômato celular em que cada pessoa só interage com seus vizinhos. O código permite repetir a mesma situação mudando apenas a ordem dos acontecimentos ou o início da checagem. Assim, conseguimos comparar o que ocorreria com a mesma mensagem em condições diferentes.')
print(y)
page(2)
h('Resultados')
p('Ao iniciar a checagem na rodada 0, antes do primeiro envio, a mediana do alcance foi de uma pessoa. Isso significa que, em pelo menos metade das execuções, a mensagem sequer saiu de quem a iniciou. Já na rodada 10, a mesma intervenção de oito rodadas resultou em uma mediana de 75 pessoas.')
y-=212
c.drawImage('resultados/alcance.png',48,y,499,212)
p('Figura 1. Alcance acumulado médio em 100 execuções por cenário. As três curvas de intervenção representam avisos anteriores ao envio. A contagem inclui quem recebeu e não repassou.','D',9,13,14)
p('Tabela 1. Alcance até a rodada 80 conforme o início do aviso anterior ao envio.','B',10,14,6)
import csv
with open('resultados/resumo.csv') as f: rows=list(csv.reader(f))[1:]
for i,row in enumerate([None]+rows):
    y-=19
    c.setFillColor(green if i==0 else '#EAF4F2' if i%2 else '#F5F7F8')
    c.rect(48,y,499,19,fill=1,stroke=0)
    vals=['Início','Média','Mediana','Redução média','Erro padrão'] if not i else ['Sem aviso' if i==1 else str(int(float(row[0])))]+[f'{float(a):.2f}'.replace('.',',') for a in row[1:5]]
    for x,v in zip([56,151,232,322,460],vals): line(x,y+5,v,'D',9,'white' if not i else ink)
y-=9
p('A redução é a diferença de alcance em relação ao cenário sem aviso, em pessoas. O erro padrão se refere às 100 diferenças pareadas.','D',9,13,12)
p('Um detalhe chama atenção ao comparar as rodadas 0 e 10. Na primeira, foram corrigidas em média 2,07 pessoas. Na segunda, 8,21. Se levássemos em consideração apenas a quantidade de pessoas corrigidas, a intervenção mais tardia pareceria melhor, mesmo tendo deixado a notícia chegar a cerca de 14 vezes o número de pessoas do primeiro cenário.')
print(y)
page(3)
h('Discussão')
p('Quando o aviso veio depois do envio, as 100 execuções de cada início reproduziram o alcance do cenário sem aviso em todas as rodadas. Para entender o motivo, basta voltar ao exemplo do grupo de família. No modelo, todos os contatos de quem enviou a mensagem já decidiram se iriam repassá-la. Corrigir o remetente impede que ele envie novamente, mas todos os seus vizinhos já tiveram contato com a notícia.')
p('Essa igualdade é uma consequência das regras. Na prática, alguém pode mudar de opinião ao receber a mesma informação de outra pessoa ou encaminhar a própria correção. Além disso, a grade não representa os contatos distantes de uma rede social. Por esses motivos, os valores encontrados descrevem a simulação e não permitem estimar a eficácia de avisos em uma plataforma real.')
h('Métodos')
p('Utilizamos uma grade de 61 × 61 células com bordas abertas e vizinhança de Moore, com até oito contatos por célula. Inicialmente, apenas a célula central compartilha a notícia. As demais estão sem contato. A cada rodada, todas as células são atualizadas simultaneamente a partir da configuração anterior.')
p('No primeiro contato com k emissores, a pessoa passa a compartilhar na rodada seguinte com probabilidade 1 − 0,69ᵏ, equivalente a uma chance independente de 31% por emissor. Caso contrário, fica desconfiada. Quem já compartilha tem 35% de chance por rodada de parar espontaneamente e passar ao estado desconfiado. Os estados desconfiado e corrigido são permanentes.')
p('Durante oito rodadas, cada propagador tem 60% de chance por rodada de ser corrigido, com prioridade sobre a parada espontânea. Na versão anterior ao envio, retiramos os corrigidos da lista de emissores daquela rodada. Na posterior, eles ainda enviam uma última vez. Os parâmetros são ilustrativos. A duração é fixa, mas a quantidade de avisos pode variar.')
p('Usamos as sementes 0 a 99 do gerador padrão do NumPy, repetindo os sorteios por posição e rodada entre cenários. O alcance é o total de células que saíram do estado sem contato até a rodada 80, incluindo a origem. O erro padrão é o desvio padrão amostral das diferenças dividido por 10.')
h('Referências e disponibilidade')
p('[1] Vosoughi, S., Roy, D. &amp; Aral, S. The spread of true and false news online. Science 359, 1146–1151 (2018). DOI 10.1126/science.aap9559.<br/>[2] Brashier, N. M. et al. Timing matters when correcting fake news. PNAS 118, e2020043118 (2021). DOI 10.1073/pnas.2020043118.','D',9,12,6)
url='https://github.com/Malirush/Arquivo---Automatos-Cel'
p(f'Código, dados e prompts de IA em <link href="{url}">{url}</link>','D',9,13,0,green)
print(y)
c.save()
