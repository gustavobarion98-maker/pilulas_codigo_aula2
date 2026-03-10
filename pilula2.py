import random
cotacao = float(input('Digite a cotação atual do dolar:'))
variacao = random.uniform(-0.015, 0.015)
nova_cotacao = cotacao* (1 + variacao)
print(f'variação simulada: {variacao:.3%}')
print(f'Nova cotação;{nova_cotacao:.2f}')
