import numpy as np
import matplotlib.pyplot as plt

# 1. Configurar o espaço físico (uma caixa de tamanho L)
L = 1.0
x = np.linspace(0, L, 1000) # 1000 pontos dentro da caixa

# 2. Definir o Nível de Energia (mude este número para 1, 2, 3 ou 4 para ver a física a mudar!)
n = 2 

# 3. A EQUAÇÃO QUÂNTICA REAL: Calcular a Função de Onda (Psi)
psi = np.sqrt(2/L) * np.sin(n * np.pi * x / L)

# 4. A REALIDADE FÍSICA: Calcular a Densidade de Probabilidade (Psi ao quadrado)
# Na física quântica, a posição exata não existe, apenas a probabilidade!
probabilidade = psi**2

# 5. DESENHAR O GRÁFICO (O laboratório virtual dele)
plt.figure(figsize=(8, 5))
plt.plot(x, psi, label=f'Onda Pura (Psi) para n = {n}', color='blue', lw=2)
plt.axhline(0, color='black', linestyle='-') # Linha do zero
plt.title('A Onda Quântica Pura (Antes de medir)')
plt.show()
plt.fill_between(x, probabilidade, color='purple', alpha=0.3)
plt.title('Onde está a Partícula? (Densidade de Probabilidade Quântica)')
plt.xlabel('Posição dentro da Caixa (x)')
plt.ylabel('Chance de Encontrar a Partícula')
plt.grid(True, linestyle='--')
plt.legend()
plt.show()