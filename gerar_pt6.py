"""
Script para gerar trabalho_analise_pt6.ipynb a partir do pt5,
preenchendo os passos 15 (comparação), 15.1 (conclusão) e 18 (referências).
"""

import json
import copy

# Carregar o notebook pt5
with open("trabalho_analise_pt5.ipynb", "r", encoding="utf-8") as f:
    nb = json.load(f)

# Encontrar e modificar as células por cell id
for cell in nb["cells"]:
    cell_id = cell.get("id", "")

    # === Passo 15: Código de comparação ===
    if cell_id == "step15":
        cell["source"] = [
            "# Passo 15 — Comparação dos Modelos\n",
            "\n",
            "import pandas as pd\n",
            "\n",
            "# Métricas do Modelo 1 (sem salary) — extraídas do Passo 9\n",
            "metricas_modelo1 = {\n",
            "    'Precision (Not Placed)': 0.70,\n",
            "    'Recall (Not Placed)': 0.58,\n",
            "    'F1-Score (Not Placed)': 0.64,\n",
            "    'Precision (Placed)': 0.85,\n",
            "    'Recall (Placed)': 0.90,\n",
            "    'F1-Score (Placed)': 0.88,\n",
            "    'Accuracy': 0.81,\n",
            "    'AUC': 0.8629\n",
            "}\n",
            "\n",
            "# Métricas do Modelo 2 (com salary previsto) — extraídas do Passo 14\n",
            "metricas_modelo2 = {\n",
            "    'Precision (Not Placed)': 0.73,\n",
            "    'Recall (Not Placed)': 0.67,\n",
            "    'F1-Score (Not Placed)': 0.70,\n",
            "    'Precision (Placed)': 0.88,\n",
            "    'Recall (Placed)': 0.90,\n",
            "    'F1-Score (Placed)': 0.89,\n",
            "    'Accuracy': 0.84,\n",
            "    'AUC': 0.8817\n",
            "}\n",
            "\n",
            "# Criar DataFrame comparativo\n",
            "df_comparacao = pd.DataFrame({\n",
            "    'Métrica': list(metricas_modelo1.keys()),\n",
            "    'Modelo 1 (sem salary)': list(metricas_modelo1.values()),\n",
            "    'Modelo 2 (com salary)': list(metricas_modelo2.values())\n",
            "})\n",
            "\n",
            "# Calcular a variação\n",
            "df_comparacao['Variação'] = df_comparacao['Modelo 2 (com salary)'] - df_comparacao['Modelo 1 (sem salary)']\n",
            "df_comparacao['Variação (%)'] = ((df_comparacao['Variação'] / df_comparacao['Modelo 1 (sem salary)']) * 100).round(2)\n",
            "\n",
            "print(\"=\" * 70)\n",
            "print(\"COMPARAÇÃO DE MÉTRICAS — MODELO 1 vs MODELO 2\")\n",
            "print(\"=\" * 70)\n",
            "print()\n",
            "print(df_comparacao.to_string(index=False))\n",
            "\n",
            "# Gráfico comparativo\n",
            "fig, axes = plt.subplots(1, 3, figsize=(15, 5))\n",
            "\n",
            "# Gráfico 1: Precision\n",
            "metricas_prec = ['Precision (Not Placed)', 'Precision (Placed)']\n",
            "x_labels = ['Not Placed', 'Placed']\n",
            "vals_m1 = [metricas_modelo1[m] for m in metricas_prec]\n",
            "vals_m2 = [metricas_modelo2[m] for m in metricas_prec]\n",
            "\n",
            "x = np.arange(len(x_labels))\n",
            "width = 0.35\n",
            "axes[0].bar(x - width/2, vals_m1, width, label='Modelo 1 (sem salary)', color='steelblue')\n",
            "axes[0].bar(x + width/2, vals_m2, width, label='Modelo 2 (com salary)', color='coral')\n",
            "axes[0].set_ylabel('Precision')\n",
            "axes[0].set_title('Precision por Classe')\n",
            "axes[0].set_xticks(x)\n",
            "axes[0].set_xticklabels(x_labels)\n",
            "axes[0].set_ylim(0.5, 1.0)\n",
            "axes[0].legend(fontsize=8)\n",
            "\n",
            "# Gráfico 2: Recall\n",
            "metricas_rec = ['Recall (Not Placed)', 'Recall (Placed)']\n",
            "vals_m1_r = [metricas_modelo1[m] for m in metricas_rec]\n",
            "vals_m2_r = [metricas_modelo2[m] for m in metricas_rec]\n",
            "\n",
            "axes[1].bar(x - width/2, vals_m1_r, width, label='Modelo 1 (sem salary)', color='steelblue')\n",
            "axes[1].bar(x + width/2, vals_m2_r, width, label='Modelo 2 (com salary)', color='coral')\n",
            "axes[1].set_ylabel('Recall')\n",
            "axes[1].set_title('Recall por Classe')\n",
            "axes[1].set_xticks(x)\n",
            "axes[1].set_xticklabels(x_labels)\n",
            "axes[1].set_ylim(0.5, 1.0)\n",
            "axes[1].legend(fontsize=8)\n",
            "\n",
            "# Gráfico 3: Accuracy e AUC\n",
            "metricas_gerais = ['Accuracy', 'AUC']\n",
            "vals_m1_g = [metricas_modelo1[m] for m in metricas_gerais]\n",
            "vals_m2_g = [metricas_modelo2[m] for m in metricas_gerais]\n",
            "\n",
            "x2 = np.arange(len(metricas_gerais))\n",
            "axes[2].bar(x2 - width/2, vals_m1_g, width, label='Modelo 1 (sem salary)', color='steelblue')\n",
            "axes[2].bar(x2 + width/2, vals_m2_g, width, label='Modelo 2 (com salary)', color='coral')\n",
            "axes[2].set_ylabel('Score')\n",
            "axes[2].set_title('Accuracy e AUC')\n",
            "axes[2].set_xticks(x2)\n",
            "axes[2].set_xticklabels(metricas_gerais)\n",
            "axes[2].set_ylim(0.7, 1.0)\n",
            "axes[2].legend(fontsize=8)\n",
            "\n",
            "plt.suptitle('Comparação de Desempenho: Modelo 1 vs Modelo 2', fontsize=14, fontweight='bold')\n",
            "plt.tight_layout()\n",
            "plt.show()\n",
        ]
        # Limpar outputs anteriores
        cell["outputs"] = []
        cell["execution_count"] = None

    # === Passo 15.1: Conclusão da Comparação ===
    elif cell_id == "step15-conclusion":
        cell["source"] = [
            "### 15.1 — Conclusão da Comparação\n",
            "\n",
            "> **O modelo melhorou após incluir o salary previsto?**\n",
            ">\n",
            "> Sim. O Modelo 2 (com salary previsto) apresentou **melhoria em todas as métricas** em relação ao Modelo 1 (sem salary):\n",
            ">\n",
            "> | Métrica | Modelo 1 | Modelo 2 | Melhoria |\n",
            "> |---------|----------|----------|----------|\n",
            "> | Precision (Not Placed) | 0.70 | 0.73 | +4.29% |\n",
            "> | Recall (Not Placed) | 0.58 | 0.67 | +15.52% |\n",
            "> | F1-Score (Not Placed) | 0.64 | 0.70 | +9.38% |\n",
            "> | Precision (Placed) | 0.85 | 0.88 | +3.53% |\n",
            "> | Recall (Placed) | 0.90 | 0.90 | 0.00% |\n",
            "> | F1-Score (Placed) | 0.88 | 0.89 | +1.14% |\n",
            "> | Accuracy | 0.81 | 0.84 | +3.70% |\n",
            "> | AUC | 0.8629 | 0.8817 | +2.18% |\n",
            ">\n",
            "> A melhoria mais significativa foi no **Recall da classe Not Placed** (+15.52%), o que indica que o Modelo 2 consegue identificar com mais eficácia os candidatos que **não foram colocados**. Isso é extremamente importante, pois o Modelo 1 perdia 42% dos candidatos rejeitados, enquanto o Modelo 2 reduz essa perda para 33%.\n",
            ">\n",
            "> **O preenchimento dos valores ausentes via regressão foi uma boa estratégia?**\n",
            ">\n",
            "> Sim. A inclusão da variável salary — mesmo com valores previstos por regressão linear — trouxe **informação adicional relevante** para o modelo de classificação. O salary tem correlação com o status de colocação, e preencher os valores ausentes com estimativas razoáveis permitiu ao modelo capturar padrões que antes estavam ocultos. A estratégia de regressão linear múltipla para imputação foi adequada, pois gerou valores coerentes com a distribuição dos dados reais.\n",
            ">\n",
            "> **Qual modelo seria recomendado para uso em produção?**\n",
            ">\n",
            "> O **Modelo 2** seria o recomendado, pois:\n",
            "> - Tem **maior AUC** (0.8817 vs 0.8629), o que indica melhor capacidade discriminativa geral\n",
            "> - Tem **melhor recall para a classe minoritária** (Not Placed), reduzindo falsos negativos\n",
            "> - Mantém ou melhora todas as demais métricas em relação ao Modelo 1\n",
            "> - A melhoria na accuracy de 81% para 84% confirma ganho global de desempenho\n",
            ">\n",
            "> **Ressalva:** Ambos os modelos ainda sofrem com o desbalanceamento das classes (148 Placed vs 67 Not Placed). Para aplicação real, seria recomendável explorar técnicas como oversampling (SMOTE), undersampling, ou modelos mais robustos (Random Forest, XGBoost) para melhorar ainda mais o desempenho na classe minoritária.\n",
        ]

    # === Passo 18: Referências ===
    elif cell_id == "references-title":
        cell["source"] = [
            "---\n",
            "## Passo 18 — Referências\n",
            "**Responsável:** Pessoa 6\n",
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

# Salvar como pt6
with open("trabalho_analise_pt6.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print("✅ trabalho_analise_pt6.ipynb gerado com sucesso!")
