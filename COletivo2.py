from random import randint
def criar_onibus(onibus_comprimento, paradas_minimas, paradas_maximas, viagens_minimas, viagens_maximas, passageiros_maximo_onibus):
    num_paradas = randint(paradas_minimas, paradas_maximas)
    numero_viagens = randint(viagens_minimas, viagens_maximas) 
    
primeiro_dia = [(0,38),(10,22),(42,9),(7,13),(22,23),(22,43),(12,15),(4,5),(40,19),
                 (11,30),(24,1),(13,9),(7,17),(7,17),(11,16),(29,1),(12,21),(16,0),(10,0)]

capacidade_maxima = 50
passageiros_iniciais = 0

def simular_dias(primeiro_dia, passageiros_iniciais=0, capacidade_maxima=50):
    passageiros = passageiros_iniciais
    resultado = []
    for parada_index, (subiram, desceram) in enumerate(primeiro_dia, start=1):
        passageiros -= desceram
        if passageiros < 0:
            passageiros = 0
        passageiros += subiram
        if passageiros > capacidade_maxima:
            passageiros = capacidade_maxima
        resultado.append((parada_index, passageiros))
    return resultado

resultado = simular_dias(primeiro_dia, passageiros_iniciais, capacidade_maxima)

for parada, quantidade in resultado:
    print(f"Parada {parada}: {quantidade} passageiros dentro do ônibus")