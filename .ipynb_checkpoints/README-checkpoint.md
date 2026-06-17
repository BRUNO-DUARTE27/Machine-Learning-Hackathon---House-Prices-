# Analise de Dados - House Prices

Projeto de analise de dados usando o dataset de precos de casas. O objetivo e preparar os dados, criar features, treinar modelos supervisionados, aplicar tecnicas nao supervisionadas e produzir visualizacoes com interpretacao.

## Estrutura

- `dados_brutos/`: arquivos originais (`train.csv`, `test.csv`, `sample_submission.csv`) e saidas tratadas.
- `notebooks/`: notebooks principais do projeto.
- `reports/`: tabelas e arquivos gerados pelas analises.
- `models/`: pasta reservada para modelos treinados.
- `src/`: pasta reservada para codigo reutilizavel.

## Notebooks

- `notebooks/dados_brutos.ipynb`: preparacao inicial, tratamento de nulos, features basicas, encoding e geracao de `train_cleaned.csv`.
- `notebooks/02_aprendizagem_supervisionada.ipynb`: regressao, classificacao, metricas e validacao cruzada.
- `notebooks/04_cluster_pca.ipynb`: K-Means, metodo do cotovelo, PCA 2D/3D e interpretacao dos clusters.
- `notebooks/05_associacao_outliers.ipynb`: Apriori, regras de associacao e deteccao de outliers com LOF.
- `notebooks/06_visualizacao_storytelling.ipynb`: graficos obrigatorios e storytelling final.

## Dependencias

Execute o arquivo abaixo na raiz do projeto:

```bat
instalar_dependencias.bat
```

Ele cria um ambiente virtual `.venv`, instala as bibliotecas necessarias e registra um kernel Jupyter chamado `Python (c3_analise_dados)`.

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

1. Rode `instalar_dependencias.bat`.
2. Abra o Jupyter Notebook ou Jupyter Lab.
3. Execute os notebooks na ordem:
   - `dados_brutos.ipynb`
   - `02_aprendizagem_supervisionada.ipynb`
   - `04_cluster_pca.ipynb`
   - `05_associacao_outliers.ipynb`
   - `06_visualizacao_storytelling.ipynb`

## Saidas esperadas

- `dados_brutos/train_cleaned.csv`
- `reports/comparativo_modelos_supervisionados.csv`
- `reports/clusters_pca.csv`
- `reports/regras_apriori.csv`
- `reports/outliers_lof.csv`
