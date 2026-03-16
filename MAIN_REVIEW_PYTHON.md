# Pontos

Grande parte aqui pode parecer `nit picks`, mas são pequenos detalhes que podem ser importantes.

1. Entry Point
    1. Para um arquivo Python, o ponto de entrada do script, quando vc está executando ele é o
       `if __name__ == "__main__":`. Isso é o que é executado quando vc chama o Python apontando para o arquivo.
       Normalmente, vc usa esse pedaço do código como função orquestradora, ou o ponto do código que chama uma função
       orquestradora. Vc pode começar o seu script escrevendo essa função, tendo em mente "como seria o código o mais
       High Level possível, se eu já tivesse todas as funções do mundo prontas pra mim"
    2. Da forma como vc montou vc declarou funções impuras, com o que chamamos de Clojure. Vc declarou a variável
       `big_table`, como estática, e constante no Top Level. Variáveis constantes desse tipo são declaradas com
       ALL_CAPS. Então seria algo como BIG_TABLE. Porém, não é recomendado se não for algo realmente como um parâmetro
       global. Para essa atividade em específico, é melhor vc receber o DataFrame que vc vai trabalhar como parâmetro da
       função. Imaginando que vc está montando uma pipeline que vai fazer aquilo com vários objetos. O Clojure, seria
       como um poor-man's object. Se quiser dá uma pesquisada sobre isso dps, mas não é recomendado para esse caso tb.
    3. Dê uma olhada sobre o conceito de funções puras. Sumarizando, são funções que não tem efeitos colaterais, e que
       sempre retornam o mesmo resultado para os mesmos parâmetros. Isso é importante para garantir que o código seja
       previsível e fácil de testar. Pensamos no código como pequenas caixas pretas, que recebem inputs, e nos devolvem
       outputs. 99% dos frameworks que o pessoal desenvolve hoje em dia funcionam dessa forma. N8N, por exemplo.
    4. Usando as funções puras, vc consegue montar uma espécie de orquestrador. A responsabilidade do orquestrador é
       apenas chamar funções e direcionar seus resultados. Não devemos ter nenhuma lógica de negócio no orquestrador.
       Veja nesse exemplo que coloquei ali no `using_pandas.py`. O Entry Point está como orquestrador. Primeiro eu
       peço, "me dê o big table". Depois eu digo, print as informações dele. Depois, crie as tabelas usando ele como
       base. A função `create_new_tables_parquet_with_pandas` também acaba sendo uma função orquestradora, se vc olhar.
2. Nomenclatura
    1. Aqui seria um ponto de consistência. Usamos print pra algo que só vai printar. Get se aquilo vai retornar alguma
       coisa. Create se aquilo vai criar alguma coisa e não retornar, por exemplo. A função `get_table_info` não retorna
       nada, então é melhor trocar para print. Assim como `print_table_sample`.