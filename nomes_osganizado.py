'''
Critérios de Avaliação
Ler corretamente o arquivo
Converter todos os nomes para minúsculo
Criar um novo arquivo
(Bônus) Ordenou corretamente em ordem alfabética
'''

with open("nomes_ficticios.txt", "r", encoding="utf-8") as arquivo_nomes:
    nomes = arquivo_nomes.readlines()
with open("nomes_organizados.txt", "w", encoding="utf-8") as arquivo_saida:
    for nome in sorted(nomes):
        arquivo_saida.write(nome.strip().lower() + "\n")
        print("arquivo criado com sucesso!")