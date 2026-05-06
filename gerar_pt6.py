"""
Script para atualizar trabalho_analise_pt6.ipynb:
1. Nomes do grupo no cabeçalho
2. Adicionar Passo 1 (OK - Dataset baixado) 
3. Adicionar Passo 2 (pesquisa LabelEncoder - referência ao passo 7)
4. Adicionar explicação do LabelEncoder antes do passo 7
5. Atualizar referências (remover número do passo)
6. Atualizar nomes dos responsáveis nas seções
"""

import json

# Carregar o notebook pt6
with open("trabalho_analise_pt6.ipynb", "r", encoding="utf-8") as f:
    nb = json.load(f)

# === 1. Atualizar nomes do grupo no cabeçalho ===
for cell in nb["cells"]:
    if cell.get("id") == "title":
        cell["source"] = [
            "# Trabalho C2 — Fatores Acadêmicos e de Empregabilidade\n",
            "**Disciplina:** Machine Learning  \n",
            "**Dataset:** Placement_Data_Full_Class.csv  \n",
            "**Grupo:**  \n",
            "- Alessandro Girondoli Dionizio  \n",
            "- Emanoel Vitor Ventura Atanazio  \n",
            "- Luis Felipe França Vieira  \n",
            "- Natalia Pianca Martins  \n",
            "- Rogeres José Prates da Silva  \n",
            "- Vitor Dornela Mascarenhas\n",
        ]
        break

# === 2 e 3. Adicionar Passo 1 e Passo 2 antes do Passo 3 ===
# Encontrar o índice da célula "step3-title"
step3_title_idx = None
for i, cell in enumerate(nb["cells"]):
    if cell.get("id") == "step3-title":
        step3_title_idx = i
        break

if step3_title_idx is not None:
    # Célula do Passo 2 (referência ao LabelEncoder)
    step2_cell = {
        "cell_type": "markdown",
        "id": "step2-title",
        "metadata": {},
        "source": [
            "### Passo 2 — Pesquisa sobre LabelEncoder\n",
            "\n",
            "> A pesquisa sobre o funcionamento da técnica de codificação **LabelEncoder** foi realizada e sua descrição está documentada antes do **Passo 7**, onde o LabelEncoder é efetivamente aplicado.\n",
        ]
    }

    # Célula do Passo 1 (download do dataset)
    step1_cell = {
        "cell_type": "markdown",
        "id": "step1-download",
        "metadata": {},
        "source": [
            "### Passo 1 — Download do Dataset\n",
            "\n",
            "> ✅ Dataset **Placement_Data_Full_Class.csv** baixado com sucesso.\n",
        ]
    }

    # Inserir na ordem: Passo 1, Passo 2, depois Passo 3
    nb["cells"].insert(step3_title_idx, step2_cell)
    nb["cells"].insert(step3_title_idx, step1_cell)

# === 4. Adicionar explicação do LabelEncoder antes do Passo 7 ===
# Procurar o título ou a seção do passo 7
step7_section_idx = None
for i, cell in enumerate(nb["cells"]):
    cell_id = cell.get("id", "")
    source_text = "".join(cell.get("source", []))
    if "Passo 7" in source_text and "LabelEncoder" in source_text and cell["cell_type"] == "markdown":
        step7_section_idx = i
        break

if step7_section_idx is not None:
    labelencoder_explanation = {
        "cell_type": "markdown",
        "id": "step2-labelencoder-desc",
        "metadata": {},
        "source": [
            "### Passo 2 — O que é o LabelEncoder?\n",
            "\n",
            "O **LabelEncoder** é uma técnica de pré-processamento de dados do scikit-learn (`sklearn.preprocessing.LabelEncoder`) utilizada para converter **variáveis categóricas** (texto) em **valores numéricos inteiros**.\n",
            "\n",
            "**Como funciona:**\n",
            "- Cada categoria única recebe um número inteiro, começando de 0\n",
            "- A atribuição é feita em **ordem alfabética**\n",
            "- Exemplo: para a coluna `gender` com valores `[F, M]`, o LabelEncoder atribuiria `F → 0` e `M → 1`\n",
            "\n",
            "**Por que é necessário:**\n",
            "- Algoritmos de Machine Learning (como Naive Bayes, Regressão Linear e Logística) trabalham com **dados numéricos**\n",
            "- Variáveis categóricas como `gender`, `workex`, `status`, etc. precisam ser convertidas para números antes de serem usadas como features nos modelos\n",
            "\n",
            "**Exemplo de uso:**\n",
            "```python\n",
            "from sklearn.preprocessing import LabelEncoder\n",
            "\n",
            "le = LabelEncoder()\n",
            "df['gender'] = le.fit_transform(df['gender'])\n",
            "# Antes: ['M', 'F', 'M', 'F'] → Depois: [1, 0, 1, 0]\n",
            "```\n",
            "\n",
            "**Limitação:** O LabelEncoder pode criar uma relação de ordem implícita entre as categorias (ex: 0 < 1 < 2), o que pode não fazer sentido para variáveis nominais. Para esses casos, alternativas como **OneHotEncoder** podem ser mais adequadas. No entanto, para este trabalho, o LabelEncoder é suficiente, pois a maioria das variáveis categóricas do dataset são binárias.\n",
        ]
    }
    nb["cells"].insert(step7_section_idx, labelencoder_explanation)

# === 5. Atualizar referências (remover número do passo) ===
for cell in nb["cells"]:
    if cell.get("id") == "references-title":
        cell["source"] = [
            "---\n",
            "## Referências\n",
            "**Responsável:** Vitor Dornela Mascarenhas\n",
            "\n",
            "> Recursos consultados durante o desenvolvimento deste trabalho:\n",
            ">\n",
            "> 1. [Scikit-learn: Machine Learning in Python](https://scikit-learn.org/stable/) — Documentação oficial do scikit-learn para classificação, regressão e métricas\n",
            "> 2. [Pandas Documentation](https://pandas.pydata.org/docs/) — Manipulação e análise de dados com DataFrames\n",
            "> 3. [Matplotlib Documentation](https://matplotlib.org/stable/contents.html) — Criação de gráficos e visualizações\n",
            "> 4. [Seaborn Documentation](https://seaborn.pydata.org/) — Visualização estatística de dados\n",
            "> 5. [Campus Placement Dataset - Kaggle](https://www.kaggle.com/datasets/benroshan/factors-affecting-campus-placement) — Dataset utilizado neste trabalho\n",
            "> 6. [Naive Bayes Classifier — Scikit-learn](https://scikit-learn.org/stable/modules/naive_bayes.html) — Documentação do classificador Naive Bayes Gaussiano\n",
            "> 7. [Linear Regression — Scikit-learn](https://scikit-learn.org/stable/modules/linear_model.html#ordinary-least-squares) — Documentação da Regressão Linear\n",
            "> 8. [LabelEncoder — Scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.LabelEncoder.html) — Codificação de variáveis categóricas\n",
            "> 9. [ROC Curve and AUC — Scikit-learn](https://scikit-learn.org/stable/modules/model_evaluation.html#roc-metrics) — Avaliação de modelos com Curva ROC e AUC\n",
            "> 10. [Handling Missing Data with Regression Imputation](https://scikit-learn.org/stable/modules/impute.html) — Técnicas de imputação de valores ausentes\n",
        ]
        break

# === 6. Atualizar nomes dos responsáveis nas seções ===
for cell in nb["cells"]:
    source = cell.get("source", [])
    new_source = []
    changed = False
    for line in source:
        original = line
        line = line.replace("**Responsável:** Pessoa 1", "**Responsável:** Luis Felipe França Vieira")
        line = line.replace("**Responsável:** Pessoa 2", "**Responsável:** Natalia Pianca Martins")
        line = line.replace("**Responsável:** Pessoa 3", "**Responsável:** Emanoel Vitor Ventura Atanazio")
        line = line.replace("**Responsável:** Pessoa 4", "**Responsável:** Rogeres José Prates da Silva")
        line = line.replace("**Responsável:** Pessoa 5", "**Responsável:** Alessandro Girondoli Dionizio")
        line = line.replace("**Responsável:** Pessoa 6", "**Responsável:** Vitor Dornela Mascarenhas")
        if line != original:
            changed = True
        new_source.append(line)
    if changed:
        cell["source"] = new_source

# Salvar
with open("trabalho_analise_pt6.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print("Notebook pt6 atualizado com sucesso!")
