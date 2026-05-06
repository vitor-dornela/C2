# Fatores Acadêmicos e de Empregabilidade 🎓📊

Este repositório contém o trabalho da disciplina de **Análise de Dados** da FAESA, focado na análise e predição de empregabilidade e salários de candidatos utilizando um modelo de classificação (Gaussian Naive Bayes) e regressão linear (Linear Regression).

**Dataset utilizado:** `Placement_Data_Full_Class.csv`

---

## 👥 Equipe e Divisão do Trabalho

O projeto foi construído de forma colaborativa e modular. O trabalho foi dividido em 6 partes, onde cada notebook reflete as contribuições específicas de cada membro do grupo até a consolidação no notebook final.

### 📓 `trabalho_analise_pt1.ipynb`
**Responsável:** Luis Felipe França Vieira
* **Objetivo:** Preparação e base de dados.
* **Passos (1 a 5):** Importação de bibliotecas, download do dataset, carregamento dos dados (`df_original`), separação dos DataFrames (sem salário e sem status).

### 📓 `trabalho_analise_pt2.ipynb`
**Responsável:** Natalia Pianca Martins
* **Objetivo:** Análise Exploratória de Dados (EDA).
* **Passos (6):** Visualização dos dados, análise de variáveis categóricas e numéricas, matriz de correlação e identificação de padrões sobre o que influencia a colocação dos candidatos.

### 📓 `trabalho_analise_pt3.ipynb`
**Responsável:** Emanoel Vitor Ventura Atanazio
* **Objetivo:** Classificação Inicial (Sem Salário).
* **Passos (7 a 9):** Aplicação de `LabelEncoder` no DataFrame sem salários, separação entre treino e teste (80/20), criação e avaliação do Modelo 1 de classificação (GaussianNB).

### 📓 `trabalho_analise_pt4.ipynb`
**Responsável:** Rogeres José Prates da Silva
* **Objetivo:** Regressão para Imputação de Salários.
* **Passos (10 a 12):** Treinamento de um modelo de Regressão Linear (`LinearRegression`) usando os dados dos alunos já colocados, para prever o salário dos alunos que não foram colocados (Not Placed), lidando com os dados faltantes (NaN).

### 📓 `trabalho_analise_pt5.ipynb`
**Responsável:** Alessandro Girondoli Dionizio
* **Objetivo:** Classificação Final (Com Salários Previstos).
* **Passos (13 a 14):** Junção dos salários reais e previstos no dataset original, aplicação de `LabelEncoder`, separação entre treino e teste, e criação do Modelo 2 de classificação.

### 📓 `trabalho_analise_pt6.ipynb` (Notebook Final)
**Responsável:** Vitor Dornela Mascarenhas
* **Objetivo:** Consolidação, Melhorias de Qualidade, Comparação e Conclusão.
* **Passos (2, 15, 18):** Compilação de todas as etapas anteriores em um único notebook limpo e contínuo.
* **✨ Melhorias Implementadas (Visando a Nota Máxima):**
  * **Dicionário de Dados:** Adicionado ao notebook para contextualizar e demonstrar o entendimento pleno das variáveis.
  * **EDA Aprofundada:** Inclusão de Boxplots e Crosstabs extras comparando notas e experiências dos candidatos *Placed* vs *Not Placed*.
  * **Exatidão Técnica:** O cálculo das métricas de comparação no Passo 15 foi 100% automatizado (via bibliotecas do scikit-learn), substituindo dados estáticos (hardcoded).
  * **Pesquisa Acadêmica:** Avaliação teórica e prática do funcionamento e limitações do algoritmo `LabelEncoder`.

---

## 🛠️ Tecnologias Utilizadas
* **Linguagem:** Python
* **Bibliotecas:** `pandas`, `numpy`, `matplotlib`, `seaborn`, `scikit-learn`
* **Ambiente:** Jupyter Notebook

## 🚀 Como Executar
Basta abrir o notebook **`trabalho_analise_pt6.ipynb`** (que contém o código completo e unificado de todas as etapas) e executá-lo de cima a baixo.
