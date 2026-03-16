# Pandas é utilizada para manipulação de dados em tabelas
import pandas as pd


# ==============================
# 1. EXTRAÇÃO DOS DADOS
# ==============================

# Lê o arquivo CSV e transforma em uma tabela (DataFrame)
dados = pd.read_csv("dados.csv")

# Mostra os dados carregados
print("Dados originais:")
print(dados)


# ==============================
# 2. FILTRO DOS DADOS
# ==============================

# Filtra apenas produtos com preço maior que 100
dados_filtrados = dados[dados["preco"] > 100]

print("\nDados após filtro (preço > 100):")
print(dados_filtrados)


# ==============================
# 3. TRANSFORMAÇÃO DOS DADOS
# ==============================

# Cria uma nova coluna chamada "valor_total"
# Calcula: preço * quantidade
dados_filtrados["valor_total"] = dados_filtrados["preco"] * dados_filtrados["quantidade"]


# Cria uma coluna de imposto (10%)
dados_filtrados["imposto"] = dados_filtrados["valor_total"] * 0.10


# Cria uma coluna com valor final
dados_filtrados["valor_final"] = dados_filtrados["valor_total"] + dados_filtrados["imposto"]


print("\nDados após transformação:")
print(dados_filtrados)


# ==============================
# 4. SALVAR RESULTADO
# ==============================

# Salva os dados transformados em um novo arquivo CSV
dados_filtrados.to_csv("dados_transformados.csv", index=False)

print("\nArquivo 'dados_transformados.csv' foi criado com sucesso!")