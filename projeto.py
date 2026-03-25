from os import system
from datetime import datetime, timedelta

def formata_valor(valor):
    return f'R$ {valor:_.2f}'.replace('.', ',').replace('_','.')

system('cls')
try:
    tipo_investimento= str(input('Escolha o tipo de investimento (CDB ou LCI): '))
    capital= float(input('Digite o valor do capital: '))
    taxa= float(input('Digite a taxa de juros mensal (em %): '))
    prazo= int(input('Digite a quantidade de meses: '))
    input('Presione Enter para calcular o montante...')

    montante= capital * (1 + taxa/100)**prazo

    hoje= datetime.now()
    vencimento= hoje + timedelta(days=30*prazo)
except ValueError:
    print('Entrada inválida!')
    print('Insira valores numéricos para o capital, taxa de juros e meses')
    
    input('\nPresione Enter para sair...')
else:
    print('\nResumo do investimento:')
    print(f'Tipo de Investimento: {tipo_investimento}')
    print(f'Capital inicial: R$ {formata_valor(capital)}')
    print(f'Taxa de juros: {taxa}% ao mês')
    print(f'Prazo: {prazo} meses')
    print(f'Montante: R$ {formata_valor(montante)}')
    print('\nDatas:')
    print(f'Data de aplicação: {hoje.strftime('%d/%m/%Y')}')
    print(f'Data de vencimento: {vencimento.strftime('%d/%m/%Y')}')

input('\nPresione Enter para sair...')