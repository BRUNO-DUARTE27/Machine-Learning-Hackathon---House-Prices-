# Analise de Dados - House Prices

Este projeto apresenta uma analise completa do dataset **House Prices**, com o objetivo de entender quais caracteristicas mais influenciam o preco de venda de imoveis.

O trabalho percorre as principais etapas de um projeto de ciencia de dados: carregamento dos dados, tratamento de valores ausentes, analise exploratoria, criacao de variaveis, aprendizagem supervisionada, clusterizacao, PCA, regras de associacao, deteccao de outliers e storytelling final.

## Objetivo

Investigar os fatores que mais explicam o valor de venda das casas, considerando variaveis como:

- qualidade geral do imovel;
- area habitavel e area total;
- bairro;
- garagem;
- porao;
- idade da casa;
- reformas;
- caracteristicas estruturais e de infraestrutura.

Ao final, o projeto mostra que o preco das casas nao depende de uma unica variavel, mas da combinacao entre qualidade, tamanho, localizacao, infraestrutura e idade do imovel.

## Estrutura do projeto

- `dados_brutos/`: arquivos originais do dataset.
  - `train.csv`: base de treino com a variavel alvo `SalePrice`.
  - `test.csv`: base de teste sem `SalePrice`.
  - `sample_submission.csv`: exemplo de formato para submissao.
  - `data_description.txt`: dicionario com a descricao das variaveis.
- `notebooks/`: notebooks principais do trabalho.
- `src/`: pasta reservada para codigo reutilizavel.
- `instalar_dependencias.bat`: script para criar ambiente virtual e instalar bibliotecas.

## Notebooks

Os notebooks foram organizados para representar cada etapa do processo analitico.

1. `notebooks/dados_brutos.ipynb`
   - Carrega os arquivos do dataset.
   - Analisa dimensoes, tipos de dados e valores ausentes.
   - Interpreta nulos importantes, como ausencia de garagem, porao ou piscina.
   - Cria variaveis iniciais.
   - Prepara a base para as proximas etapas.

2. `notebooks/aprendizagem_supervisionada.ipynb`
   - Aplica modelos supervisionados.
   - Trabalha com regressao para previsao de preco.
   - Trabalha com classificacao para separar casas por faixa de valor.
   - Compara metricas e desempenho dos modelos.

3. `notebooks/cluster_pca.ipynb`
   - Aplica K-Means para segmentar casas com perfis parecidos.
   - Usa PCA para reduzir dimensionalidade e visualizar agrupamentos.
   - Ajuda a interpretar diferentes tipos de imoveis dentro da base.

4. `notebooks/associacao_outliers.ipynb`
   - Usa Apriori para encontrar regras de associacao entre caracteristicas.
   - Analisa combinacoes como alta qualidade, area grande, garagem e preco alto.
   - Detecta outliers com base em padroes incomuns da base.

5. `notebooks/storytelling.ipynb`
   - Notebook final do projeto.
   - Reune o resumo de cada etapa do trabalho.
   - Explica o processo analitico de ponta a ponta.
   - Traz graficos, tabelas e referencias aos arquivos de `dados_brutos/`.
   - Funciona como a apresentacao final da analise.

## Storytelling final

O arquivo `notebooks/storytelling.ipynb` e a entrega principal para leitura e apresentacao.

Ele resume cada etapa do trabalho e mostra como os resultados foram construidos:

- leitura dos arquivos originais;
- consulta ao dicionario de dados;
- analise de valores ausentes;
- distribuicao da variavel `SalePrice`;
- correlacoes com o preco;
- criacao de features como `TotalSF` e `HouseAge`;
- impacto da qualidade geral do imovel;
- diferencas de preco entre bairros;
- importancia de garagem, porao e piscina;
- analise de idade do imovel;
- identificacao de outliers;
- conexao com os notebooks de modelagem, clusterizacao, PCA e associacao;
- conclusao final sobre os fatores que explicam o preco das casas.

Em resumo, o storytelling mostra que os precos sao explicados principalmente pela combinacao de **qualidade geral**, **area**, **localizacao**, **infraestrutura** e **idade do imovel**.

## Dependencias

Para instalar as dependencias, execute na raiz do projeto:

```bat
instalar_dependencias.bat
```

Esse script cria um ambiente virtual `.venv`, instala as bibliotecas usadas no projeto e registra um kernel Jupyter chamado:

```text
Python (c3_analise_dados)
```

## Bibliotecas usadas

- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn
- xgboost
- mlxtend
- jupyter
- notebook
- ipykernel

## Como executar

1. Execute `instalar_dependencias.bat`.
2. Abra o Jupyter Notebook ou Jupyter Lab.
3. Selecione o kernel `Python (c3_analise_dados)`.
4. Execute os notebooks nesta ordem:
   - `dados_brutos.ipynb`
   - `aprendizagem_supervisionada.ipynb`
   - `cluster_pca.ipynb`
   - `associacao_outliers.ipynb`
   - `storytelling.ipynb`

O notebook `storytelling.ipynb` deve ser executado por ultimo, pois ele consolida e explica o processo completo do trabalho.

## Conclusao

O projeto demonstra uma analise completa de precos de casas, combinando tecnicas exploratorias, modelos de machine learning, segmentacao, regras de associacao, deteccao de outliers e comunicacao dos resultados.

A principal conclusao e que casas mais caras tendem a reunir alguns fatores em conjunto: melhor qualidade geral, maior area, boa infraestrutura, bairro valorizado e menor idade. O storytelling final organiza esses achados em uma narrativa unica, facilitando a apresentacao e a compreensao do trabalho.
