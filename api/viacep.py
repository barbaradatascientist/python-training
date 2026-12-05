import requests

dados_cep = [
    {
        "cep": "30628-020",
        "logradouro": "Rua W Quatro",
        "complemento": "",
        "unidade": "",
        "bairro": "Pongelupe (Barreiro)",
        "localidade": "Belo Horizonte",
        "uf": "MG",
        "estado": "Minas Gerais",
        "regiao": "Sudeste",
        "ibge": "3106200",
        "gia": "",
        "ddd": "31",
        "siafi": "4123"
    },
    
    {
        "cep": "01001-000",
        "logradouro": "Praça da Sé",
        "complemento": "lado ímpar",
        "unidade": "",
        "bairro": "Sé",
        "localidade": "São Paulo",
        "uf": "SP",
        "estado": "São Paulo",
        "regiao": "Sudeste",
        "ibge": "3550308",
        "gia": "1004",
        "ddd": "11",
        "siafi": "7107"
    },
    
    {
        "cep": "30628-060",
        "logradouro": "Rua Augusto Degois",
        "complemento": "",
        "unidade": "",
        "bairro": "Pongelupe (Barreiro)",
        "localidade": "Belo Horizonte",
        "uf": "MG",
        "estado": "Minas Gerais",
        "regiao": "Sudeste",
        "ibge": "3106200",
        "gia": "",
        "ddd": "31",
        "siafi": "4123"
    }
]


def callApi(cep):
    
    requisicao = requests.get(f"https://viacep.com.br/ws/{cep}/json/")

    if requisicao.status_code == 200:
        dados = requisicao.json()
        if dados.get('erro'):
            print('CEP não encontrado na API!')
        else:
            print(f'\nLogradouro: {dados['logradouro']}\nBairro: {dados['bairro']}\nCidade: {dados['localidade']}')
    else: 
        print(f'Erro na requisição: status,', requisicao.status_code) 
    

#Pedir cep ao usuário
cep = input('Insira um Cep: ').strip().replace('-', '')

if not cep.isdigit() or len(cep) != 8:
    print('Insto não é um CEP válido!')
else: 
    for item in dados_cep:
        if cep == item['cep'].replace('-', ''):
            print(f'\nEncontrado no banco local -----\nLogradouro: {item['logradouro']}\nBairro: {item['bairro']}\nCidade: {item['localidade']}')
            break
    else: 
        callApi(cep)


