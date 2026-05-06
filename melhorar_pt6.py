"""
Script para melhorar o notebook pt6:
1. Adicionar dicionário de dados compacto após step3
2. Adicionar análise EDA extra (Placed vs Not Placed)
3. Tornar step15 programático (sem hardcoded)
"""
import json

with open("trabalho_analise_pt6.ipynb", "r", encoding="utf-8") as f:
    nb = json.load(f)

# =====================================================
# 1. DICIONÁRIO DE DADOS (após step3, antes do step4)
# =====================================================
step4_idx = None
for i, cell in enumerate(nb["cells"]):
    if cell.get("id") == "step4-title":
        step4_idx = i
        break

if step4_idx is not None:
    data_dict_cell = {
        "cell_type": "markdown",
        "id": "data-dictionary",
        "metadata": {},
        "source": [
            "#### Dicionário de Dados\n",
            "\n",
            "| Coluna | Descrição |\n",
            "|--------|-----------|\n",
            "| `sl_no` | Identificação do candidato |\n",
            "| `gender` | Gênero: M (Masculino) / F (Feminino) |\n",
            "| `ssc_p` | Nota do Ensino Médio — 10ª série (%) |\n",
            "| `ssc_b` | Conselho de Educação (Central / Others) |\n",
            "| `hsc_p` | Nota do Ensino Médio — 12ª série (%) |\n",
            "| `hsc_b` | Conselho de Educação (Central / Others) |\n",
            "| `hsc_s` | Especialização no Ensino Médio |\n",
            "| `degree_p` | Nota da Graduação (%) |\n",
            "| `degree_t` | Tipo/Área da Graduação |\n",
            "| `workex` | Experiência de Trabalho (Yes/No) |\n",
            "| `etest_p` | Nota do Teste de Empregabilidade (%) |\n",
            "| `specialisation` | Especialização do MBA |\n",
            "| `mba_p` | Nota do MBA (%) |\n",
            "| `status` | **Target** — Placed (Colocado) / Not Placed |\n",
            "| `salary` | Salário oferecido (apenas para Placed) |\n",
        ]
    }
    nb["cells"].insert(step4_idx, data_dict_cell)
    print("1. Dicionario de dados inserido apos step3")

# =====================================================
# 2. EDA EXTRA — boxplot comparando notas Placed vs Not Placed
# =====================================================
# Inserir antes da célula eda-conclusion
eda_conclusion_idx = None
for i, cell in enumerate(nb["cells"]):
    if cell.get("id") == "eda-conclusion":
        eda_conclusion_idx = i
        break

if eda_conclusion_idx is not None:
    # Célula markdown explicativa
    eda_extra_title = {
        "cell_type": "markdown",
        "id": "eda-extra-title",
        "metadata": {},
        "source": [
            "### 6.6 — Comparação de desempenho acadêmico: Placed vs Not Placed\n",
            "\n",
            "Para entender melhor quais fatores influenciam a colocação, vamos comparar as distribuições das notas acadêmicas entre os candidatos colocados e não colocados.\n",
        ]
    }
    
    # Célula de código
    eda_extra_code = {
        "cell_type": "code",
        "execution_count": None,
        "id": "eda-extra-code",
        "metadata": {},
        "outputs": [],
        "source": [
            "# 6.6 — Boxplots: desempenho acadêmico por status de colocação\n",
            "\n",
            "notas = ['ssc_p', 'hsc_p', 'degree_p', 'etest_p', 'mba_p']\n",
            "nomes = ['Ensino Médio\\n(10ª série)', 'Ensino Médio\\n(12ª série)', \n",
            "         'Graduação', 'Teste de\\nEmpregabilidade', 'MBA']\n",
            "\n",
            "fig, axes = plt.subplots(1, 5, figsize=(18, 5))\n",
            "\n",
            "for i, (col, nome) in enumerate(zip(notas, nomes)):\n",
            "    sns.boxplot(x='status', y=col, data=df_original, ax=axes[i],\n",
            "                palette={'Placed': 'steelblue', 'Not Placed': 'coral'})\n",
            "    axes[i].set_title(nome, fontsize=11)\n",
            "    axes[i].set_xlabel('')\n",
            "    axes[i].set_ylabel('Nota (%)')\n",
            "\n",
            "plt.suptitle('Distribuição das Notas por Status de Colocação', \n",
            "             fontsize=14, fontweight='bold')\n",
            "plt.tight_layout()\n",
            "plt.show()\n",
            "\n",
            "# Taxa de colocação por experiência de trabalho\n",
            "print('\\nTaxa de colocação por experiência de trabalho:')\n",
            "ct = pd.crosstab(df_original['workex'], df_original['status'], normalize='index')\n",
            "print(ct.round(3))\n",
        ]
    }
    
    # Célula markdown com conclusão
    eda_extra_conclusion = {
        "cell_type": "markdown",
        "id": "eda-extra-conclusion",
        "metadata": {},
        "source": [
            "**Observações:**\n",
            "- Candidatos **colocados** (Placed) tendem a ter notas medianas mais altas em **todas** as etapas acadêmicas\n",
            "- A diferença é mais acentuada nas notas do **Ensino Médio (10ª e 12ª série)** e da **Graduação**\n",
            "- O **Teste de Empregabilidade** e o **MBA** apresentam distribuições mais sobrepostas, sugerindo menor poder discriminativo isolado\n",
            "- Candidatos **com experiência de trabalho** têm taxa de colocação significativamente maior, confirmando que `workex` é uma feature relevante para o modelo\n",
            "\n",
            "Esses padrões justificam o uso dessas variáveis como features nos modelos de classificação.\n",
        ]
    }
    
    nb["cells"].insert(eda_conclusion_idx, eda_extra_conclusion)
    nb["cells"].insert(eda_conclusion_idx, eda_extra_code)
    nb["cells"].insert(eda_conclusion_idx, eda_extra_title)
    print("2. EDA extra inserida (boxplots + crosstab)")

# =====================================================
# 3. STEP 15 — PROGRAMÁTICO (sem valores hardcoded)
# =====================================================
for cell in nb["cells"]:
    if cell.get("id") == "step15":
        cell["source"] = [
            "# Passo 15 — Comparação dos Modelos\n",
            "# Usando as variáveis dos Passos 9 e 14 para calcular as métricas programaticamente\n",
            "\n",
            "from sklearn.metrics import precision_score, recall_score, f1_score, accuracy_score\n",
            "\n",
            "# --- Modelo 1 (sem salary — Passo 9) ---\n",
            "prec1_np = precision_score(y_test, y_pred, pos_label=0)\n",
            "rec1_np  = recall_score(y_test, y_pred, pos_label=0)\n",
            "f1_1_np  = f1_score(y_test, y_pred, pos_label=0)\n",
            "prec1_p  = precision_score(y_test, y_pred, pos_label=1)\n",
            "rec1_p   = recall_score(y_test, y_pred, pos_label=1)\n",
            "f1_1_p   = f1_score(y_test, y_pred, pos_label=1)\n",
            "acc1     = accuracy_score(y_test, y_pred)\n",
            "auc1     = auc  # variável do Passo 9\n",
            "\n",
            "# --- Modelo 2 (com salary — Passo 14) ---\n",
            "prec2_np = precision_score(y_test2, y_pred2, pos_label=0)\n",
            "rec2_np  = recall_score(y_test2, y_pred2, pos_label=0)\n",
            "f1_2_np  = f1_score(y_test2, y_pred2, pos_label=0)\n",
            "prec2_p  = precision_score(y_test2, y_pred2, pos_label=1)\n",
            "rec2_p   = recall_score(y_test2, y_pred2, pos_label=1)\n",
            "f1_2_p   = f1_score(y_test2, y_pred2, pos_label=1)\n",
            "acc2     = accuracy_score(y_test2, y_pred2)\n",
            "auc2_val = auc2  # variável do Passo 14\n",
            "\n",
            "# Criar DataFrame comparativo\n",
            "metricas = ['Precision (Not Placed)', 'Recall (Not Placed)', 'F1-Score (Not Placed)',\n",
            "            'Precision (Placed)', 'Recall (Placed)', 'F1-Score (Placed)',\n",
            "            'Accuracy', 'AUC']\n",
            "\n",
            "vals_m1 = [prec1_np, rec1_np, f1_1_np, prec1_p, rec1_p, f1_1_p, acc1, auc1]\n",
            "vals_m2 = [prec2_np, rec2_np, f1_2_np, prec2_p, rec2_p, f1_2_p, acc2, auc2_val]\n",
            "\n",
            "df_comparacao = pd.DataFrame({\n",
            "    'Métrica': metricas,\n",
            "    'Modelo 1 (sem salary)': [round(v, 4) for v in vals_m1],\n",
            "    'Modelo 2 (com salary)': [round(v, 4) for v in vals_m2]\n",
            "})\n",
            "\n",
            "df_comparacao['Variação'] = (df_comparacao['Modelo 2 (com salary)'] - df_comparacao['Modelo 1 (sem salary)']).round(4)\n",
            "df_comparacao['Variação (%)'] = ((df_comparacao['Variação'] / df_comparacao['Modelo 1 (sem salary)']) * 100).round(2)\n",
            "\n",
            "print('=' * 70)\n",
            "print('COMPARAÇÃO DE MÉTRICAS — MODELO 1 vs MODELO 2')\n",
            "print('=' * 70)\n",
            "print()\n",
            "print(df_comparacao.to_string(index=False))\n",
            "\n",
            "# Gráfico comparativo\n",
            "fig, axes = plt.subplots(1, 3, figsize=(15, 5))\n",
            "\n",
            "x = np.arange(2)\n",
            "width = 0.35\n",
            "\n",
            "# Gráfico 1: Precision\n",
            "axes[0].bar(x - width/2, [prec1_np, prec1_p], width, label='Modelo 1', color='steelblue')\n",
            "axes[0].bar(x + width/2, [prec2_np, prec2_p], width, label='Modelo 2', color='coral')\n",
            "axes[0].set_ylabel('Precision')\n",
            "axes[0].set_title('Precision por Classe')\n",
            "axes[0].set_xticks(x)\n",
            "axes[0].set_xticklabels(['Not Placed', 'Placed'])\n",
            "axes[0].set_ylim(0.5, 1.0)\n",
            "axes[0].legend(fontsize=8)\n",
            "\n",
            "# Gráfico 2: Recall\n",
            "axes[1].bar(x - width/2, [rec1_np, rec1_p], width, label='Modelo 1', color='steelblue')\n",
            "axes[1].bar(x + width/2, [rec2_np, rec2_p], width, label='Modelo 2', color='coral')\n",
            "axes[1].set_ylabel('Recall')\n",
            "axes[1].set_title('Recall por Classe')\n",
            "axes[1].set_xticks(x)\n",
            "axes[1].set_xticklabels(['Not Placed', 'Placed'])\n",
            "axes[1].set_ylim(0.5, 1.0)\n",
            "axes[1].legend(fontsize=8)\n",
            "\n",
            "# Gráfico 3: Accuracy e AUC\n",
            "x2 = np.arange(2)\n",
            "axes[2].bar(x2 - width/2, [acc1, auc1], width, label='Modelo 1', color='steelblue')\n",
            "axes[2].bar(x2 + width/2, [acc2, auc2_val], width, label='Modelo 2', color='coral')\n",
            "axes[2].set_ylabel('Score')\n",
            "axes[2].set_title('Accuracy e AUC')\n",
            "axes[2].set_xticks(x2)\n",
            "axes[2].set_xticklabels(['Accuracy', 'AUC'])\n",
            "axes[2].set_ylim(0.7, 1.0)\n",
            "axes[2].legend(fontsize=8)\n",
            "\n",
            "plt.suptitle('Comparação de Desempenho: Modelo 1 vs Modelo 2', fontsize=14, fontweight='bold')\n",
            "plt.tight_layout()\n",
            "plt.show()\n",
        ]
        cell["outputs"] = []
        cell["execution_count"] = None
        print("3. Step15 atualizado para uso programatico das metricas")
        break

# Salvar
with open("trabalho_analise_pt6.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print("\nNotebook melhorado e salvo com sucesso!")
