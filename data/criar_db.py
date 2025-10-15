# %%

import pandas as pd
import sqlite3

# 1 - decionário com o nome dos csvs e o nome das tabelas que vão ser criadas
arquivos_tabelas = {
    "lancamentos-comerciais-por-distribuidoras.csv": "lancamentos_comerciais",

}

# 2 - nome do arquivo d banco que será criado
db_file = "ancine_lancamentos_comerciais.db"

# 3 - criar (ou conectar a) um banco sqlite

conn = sqlite3.connect(db_file)

# 4 - loop para ler cada csv e salvar no banco

for arquivo, tabela in arquivos_tabelas.items():
    print(f"Importando {arquivo} para a tabela {tabela}...")
    df = pd.read_csv(arquivo, sep=';')
    df.to_sql(tabela, conn, if_exists="replace", index=False)

# 6. fecha a conexão

conn.close()

print("✅ Banco criado com sucesso:")
print("Tabelas importadas:", ", ".join(arquivos_tabelas.values()))
# %%
