import os
import pandas as pd
from dotenv import load_dotenv
from twilio.rest import Client  

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))

account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")

client = Client(account_sid, auth_token)

lista_meses = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho']

base_path = os.path.join(os.path.dirname(__file__), '..', 'data')

for mes in lista_meses:
    print(f"\n Processando: {mes}")

    caminho_arquivo = os.path.join(base_path, f'{mes}.xlsx')

    try:
        tabela = pd.read_excel(caminho_arquivo)
    except FileNotFoundError:
        print(f"❌ Arquivo não encontrado: {caminho_arquivo}")
        continue

    filtro = tabela['Vendas'] > 55000

    if filtro.any():
        vendedor = tabela.loc[filtro, 'Vendedor'].values[0]
        vendas = tabela.loc[filtro, 'Vendas'].values[0]

        mensagem = f' No mês {mes}, o vendedor {vendedor} teve vendas de R$ {vendas:,.2f}'
        print(mensagem)

        try:
            message = client.messages.create(
                to="+5581973111525",
                from_="+13187222503",
                body=mensagem
            )
            print(f"✅ SMS enviado! SID: {message.sid}")

        except Exception as e:
            print(f" Erro ao enviar SMS: {e}")

    else:
        print(" Nenhuma venda acima de 55k nesse mês.")

print("\n Processamento finalizado.")