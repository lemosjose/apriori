# apriori

Código de resolução para a atividde 05 proposta para a disciplina de IA no IFTM, aplicando princípios ensinados na disciplina 

## Teste

Rode o Projeto localmente com: 

```bash
uv sync
uv run src/main.py
``` 


## Pedido na atividade 

Explicação em linguagem de negócios (como proposto, uma explicação a ser feita de um analista de dados para um gestor): 

A partir da uma análise de dados com o dataset próprio do mercado, considerando vários clientes anônimos e com organização totalmente randômicas, podemos perceber quantos itens frequentemente são comprados juntos. 

Considerando isso, podemos colocar produtos frequentemente comprados juntos no mesmo campo de visão, e, caso tenham uma relação de dependência (uma grande chance de que quem compra X necessariamente compra Y), promoções podem ser feitas se a pessoa comprar esse conjunto, o que pode ser melhor visto e/ou recebido que promoções de items sem correlação explícita

Resposta às questões orientadoras:

1. Quais produtos apresentam maior associação entre si?

Para esse conjunto de dados, arroz e feijao, açúcar e café, manteiga e pão, e derivados desses citados.

2. Existem produtos que funcionam como “âncora” para outras compras?

Sim, é isso que a "confiança" explica, mesmo que não pareçam ter qualquer relação, muitas vezes, um item acaba sendo comprado junto com outro, ou seja, aquele perfil de cliente tende a comprar aquele produto se saiu de casa para comprar o outro. 

3. Quais regras possuem maior potencial para ações promocionais?

Especialmente os protudos com maiores confianças e lift (nesse dataset - [arroz, pao] && [leite, feijao], por exemplo), que indicam um perfil muito frequente de comprador e produtos dependentes um do outro.

4. Alguma regra encontrada pode ser considerada enganosa ou 
pouco útil? Por quê?

Sim, a confiança, sem analisarmos o quanto ela é frequente, pode indicar somente um comportamento randômico e/ou pontual em compras específicas de alguns clientes, e não um perfil de compra ou padrão.

5. Como os resultados podem impactar o layout do supermercado ou estratégias de venda?

Trocando items que aparentam não ter correlação para o mesmo campo de visão, mudando certos setores para que itens dependentes estejam próximos e com kits promocionais (para atrair uma compra conjunta maior), etc.

