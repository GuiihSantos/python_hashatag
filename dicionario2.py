registros = [
    {"Nome": "Ana Silva", "Idade": 22, "Cidade": "São Paulo"},
    {"Nome": "Bruno Costa", "Idade": 17, "Cidade": "Rio de Janeiro"},
    {"Nome": "Carla Souza", "Idade": 19, "Cidade": "Belo Horizonte"},
    {"Nome": "Diego Martins", "Idade": None, "Cidade": "Curitiba"},
    {"Nome": "Eduarda Lima", "Idade": 16, "Cidade": "Recife"},
    {"Nome": "Felipe Rocha", "Idade": 30, "Cidade": "Porto Alegre"},
    {"Nome": "Gabriela Alves", "Idade": None, "Cidade": "Fortaleza"},
    {"Nome": "Henrique Melo", "Idade": 18, "Cidade": "Brasília"},
    {"Nome": "Isabela Fernandes", "Idade": None, "Cidade": "Salvador"},
    {"Nome": "João Pereira", "Idade": 20, "Cidade": "Manaus"}
]

for valor in registros:
    if(valor["Idade"] is None):
        valor["Idade"] = 10
        print(valor)

