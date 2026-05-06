👤 Luis Felipe França Vieira — Base do Projeto
Passos 1, 3, 4, 5

Monta o notebook base
Carrega o dataset, cria df_original, df_no_salary, remove salary
Essa é a única parte que todos dependem, então ela faz primeiro e compartilha o notebook/dados
É a menor parte justamente por ser o alicerce


👤 Natalia Pianca Martins — EDA completa
Passo 6

Trabalha direto no CSV, independente das outras partes
Faz toda a análise exploratória (gráficos, distribuições, correlações)
Escreve as conclusões
Só encaixa no notebook final no momento de juntar


👤 Emanoel Vitor Ventura Atanazio — LabelEncoder + Modelo de Classificação (sem salary)
Passos 7, 8, 9

Também pode trabalhar direto no CSV, recriando df_no_salary localmente
Aplica LabelEncoder, treina o modelo, calcula as métricas
Comenta os resultados


👤 Rogeres José Prates da Silva — Regressão para prever salários
Passos 10, 11, 12

Trabalha direto no CSV, recriando df_no_status localmente
Aplica LabelEncoder, separa quem tem/não tem salary
Treina regressão linear e preenche os salários ausentes


👤 Alessandro Girondoli Dionizio — Classificação com df_original completo
Passos 13, 14

Pega o resultado de Rogeres (salários previstos)
Copia salary para df_original e retreina o modelo de classificação
Calcula as métricas novamente


👤 Vitor Dornela Mascarenhas — Comparação, Referências e Revisão
Passos 2, 15, 16, 18

Pesquisa sobre LabelEncoder
Compara os resultados de Emanoel e Alessandro
Escreve a conclusão final
Junta as referências do grupo
Revisa e organiza o notebook final