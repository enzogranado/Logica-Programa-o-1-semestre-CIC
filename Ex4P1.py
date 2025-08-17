print("**** LISTA DE PRODUTOS ****")
lista = []
soma_produtos = []
ok = False
while not ok: 
    print("***Digite pare se quiser parar***")
    nome = input("Digite o nome do produto: ")
    if nome == ('pare'): 
        ok = True
    else: 
        preco = int(input("Digite o preco do produto: "))
        quantidade = int(input("Digite a quantidade do produto: "))
        lista.append(nome)
        lista.append(preco)
        lista.append(quantidade) 
        print(lista)
for i in range(1,lista(len),2):
    lista[1].append(soma_produtos)
    
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

# Dados da tabela fornecida
intervalos = [38.8, 39.05, 39.3, 39.55, 39.8, 40.05, 40.3, 40.55, 40.8, 41.05, 41.3]
contagens = [2, 0, 5, 0, 8, 19, 31, 22, 10, 3]

# Cálculo dos pontos médios e parâmetros estatísticos
pontos_medios = [(intervalos[i] + intervalos[i+1])/2 for i in range(len(intervalos)-1)]
mu = np.average(pontos_medios, weights=contagens)
sigma = np.sqrt(np.average((pontos_medios - mu)**2, weights=contagens))

# Configuração do gráfico
plt.figure(figsize=(10, 6))
plt.bar(pontos_medios, contagens, width=0.2, alpha=0.7, color='blue', edgecolor='black', label='Dados Observados')

# Curva gaussiana ajustada
x = np.linspace(38.8, 41.3, 200)
y = norm.pdf(x, mu, sigma) * sum(contagens) * 0.25  # Ajuste de escala
plt.plot(x, y, 'r-', linewidth=2, label=f'Curva Gaussiana\n(μ = {mu:.1f} cm, σ = {sigma:.1f} cm)')

# Detalhes estéticos
plt.title('Distribuição de Distâncias de Bolinhas com Ajuste Gaussiano', fontsize=14)
plt.xlabel('Distância (cm)', fontsize=12)
plt.ylabel('Número de Eventos', fontsize=12)
plt.xticks(np.arange(38.8, 41.4, 0.5))
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.legend()
plt.tight_layout()

plt.show()