# Abre o arquivo no modo de leitura
with open("lei1891.txt", "r", encoding="utf-8") as arquivo:
    # Lê todas as linhas do arquivo
    linhas = arquivo.readlines()

# Percorre as linhas e imprime apenas as que contêm a palavra "estados"
for linha in linhas:
    if "estados" in linha.lower():  # .lower() para ignorar maiúsculas/minúsculas
        print(linha.strip())
