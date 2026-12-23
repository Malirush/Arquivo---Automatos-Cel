Investigue como o momento da checagem afeta o alcance de uma notícia falsa. Compare duas situações em que o aviso chega ao remetente imediatamente antes ou logo depois do envio. Mantenha a duração da intervenção fixa e varie a rodada em que ela começa.

**Modelo**

Implemente em Python um autômato celular com atualização simultânea, grade de 61 × 61 células, bordas abertas e vizinhança de Moore. Comece com um propagador no centro e as demais pessoas sem contato com a notícia.

Cada propagador envia a mensagem a todos os vizinhos. Na primeira exposição a k emissores, a pessoa decide compartilhar na rodada seguinte com probabilidade 1 − 0,69ᵏ. Caso contrário, torna-se desconfiada. A cada rodada, um propagador tem 35% de chance de parar espontaneamente e passar ao estado desconfiado. Durante a checagem, tem também 60% de chance de ser corrigido. Dê prioridade à correção. Desconfiados e corrigidos permanecem nesses estados.

**Experimento**

Simule 80 rodadas. Compare o controle sem aviso com intervenções de oito rodadas iniciadas nas rodadas 0, 5, 10, 15, 20, 25 e 30. Use sementes de 0 a 99 e repita os mesmos sorteios por posição e rodada entre cenários.

**Análise**

Conte cada pessoa alcançada uma única vez, incluindo o propagador inicial. Calcule a média e a mediana do alcance final, a redução média em relação ao controle e o erro padrão das diferenças pareadas por semente. Exporte as séries em CSV e apresente a evolução do alcance médio em um gráfico.

Explique como a decisão na primeira exposição influencia o efeito de corrigir alguém após o envio. Discuta os limites de aplicar os resultados a redes sociais reais.
