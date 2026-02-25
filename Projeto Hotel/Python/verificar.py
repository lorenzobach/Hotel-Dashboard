import pandas as pd

print("Verificar:")
print("1 - Dados originais")
print("2 - Dados tratados")

opcao=input("Escolha uma opção: ")


if opcao == '1':
    caminho = 'Dados\hotel_bookings.csv'
elif opcao == '2':
    caminho = 'Dados\hotel_bookings_limpo.csv'
else:
    print("Opção invalida!")
    caminho = None

if caminho:
    try:
        dados = pd.read_csv(caminho)
        print(dados.info())
        print("-" * 10)
        print("Nulos por coluna:")
        print(dados.isnull().sum())
        print("-" * 10)
        print("Duplicatas:")
        print(dados.duplicated().sum())

    except FileNotFoundError:
        print("Erro: O arquivo selecionado não foi encontrado!")
