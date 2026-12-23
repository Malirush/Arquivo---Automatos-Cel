# Quanto muda o alcance de uma notícia falsa quando a checagem chega antes do repasse?

Luis Felipe Coelho Garcia de Lima • UFRPE • Autômatos Celulares 2026.2

[Artigo](artigo.pdf) · [Prompt de reprodução](PROMPTS.md) · [Dados resumidos](resultados/resumo.csv)

![Alcance acumulado](resultados/alcance.png)

O autômato representa uma rede local hipotética. Cada célula decide uma única vez se vai repassar a mensagem. O aviso pode bloquear o envio atual ou apenas os próximos. Os números são simulados.

## Reprodução

Em um ambiente virtual com Python 3.12, na raiz do projeto, execute na ordem abaixo.

```bash
python -m pip install -r requirements.txt
python teste.py
python simulacao.py
python simulacao.py --depois
python analisar.py
python analisar.py --depois
python artigo.py
```

O último comando recria o PDF. Para mudar o endereço do repositório, edite a variável url em artigo.py. Ao alterar parâmetros, revise também o texto e a figura antes de gerar o artigo novamente.

## Leitura dos resultados

Cada arquivo series contém 100 sementes × 8 condições × 81 observações, incluindo a inicial. O início −1 indica ausência de checagem. O turno t registra o estado antes da atualização t. Os estados são mutuamente exclusivos e somam 3.721. A coluna ativos_finais representa a média de pessoas ainda compartilhando no turno 80.

Os arquivos series.csv e resumo.csv correspondem à correção antes do envio. series_depois.csv e depois.csv correspondem à correção posterior. Cada execução de analisar.py --depois verifica se o alcance coincide com o controle em todas as sementes e rodadas. A igualdade depende de contatos fixos, envio simultâneo a todos os vizinhos e decisão irreversível na primeira exposição.

## Uso de inteligência artificial

O ChatGPT com Codex sugeriu o tema, definiu os parâmetros do modelo, implementou e executou as simulações, analisou os resultados e redigiu o artigo. O arquivo [PROMPTS.md](PROMPTS.md) reúne as instruções técnicas para reproduzir o estudo, consolidadas após os experimentos.

A solicitação inicial incluiu o seguinte trecho do enunciado da disciplina.

> Texto em formato científico (modelo Nature 'Scientific Report' ou Science) explicando por que seu código é relevante e para quê ele serve ( min 2 páginas, max 6 páginas , colocar códigos-fonte em *seu github e texto prompt IA* que usou e colocar link de acesso no texto)

Na sequência, o autor solicitou a conferência dos temas registrados na turma e a elaboração do trabalho com base na proposta de simular a propagação de notícias falsas. Indicou um texto acadêmico anterior como referência de estilo.

A planilha [Resultados.xlsx](Resultados.xlsx) contém uma cópia dos quatro CSVs para consulta. Novas execuções atualizam os CSVs e o gráfico. A planilha permanece com os dados da versão publicada.
