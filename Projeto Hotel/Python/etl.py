import pandas as pd

dados = pd.read_csv('Dados\hotel_bookings.csv')

#coluna company é de maioria nula
dados = dados.drop('company', axis=1)

#preenche os nulos
dados['children'] = dados['children'].fillna(0)
dados['country'] = dados['country'].fillna('Unknown')
dados['agent'] = dados['agent'].fillna(0)

#muda o formato da coluna 'reservation_status_date' para datetime
dados['reservation_status_date'] = pd.to_datetime(dados['reservation_status_date'])

#remove duplicatas
dados = dados.drop_duplicates()

dados.to_csv('Dados\hotel_bookings_limpo.csv', index=False)