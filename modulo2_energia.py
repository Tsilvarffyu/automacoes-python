import numpy as np
from scipy.linalg import eigh

print("🧠 LABORATÓRIO DO MIT: PROCESSO DE MEDIÇÃO QUÂNTICA 🧠\n")

# 1. Criamos a Matriz Hamiltoniana do sistema (o nosso "holofote")
# Esta matriz representa as forças físicas que atuam sobre a partícula
matriz_holofote = np.array([[3.0, 1.0],
                            [1.0, 5.0]])

print("--- MATRIZ DO SISTEMA FÍSICO ---")
print(matriz_holofote)
print("--------------------------------\n")

# 2. O COMPUTADOR FAZ O TRABALHO CHATO: 
# A função 'eigh' calcula instantaneamente os Valores Próprios e Vetores Próprios
valores_proprios, vetores_proprios = eigh(matriz_holofote)

# 3. Extraímos os resultados reais da natureza
print("--- NÍVEIS DE ENERGIA REAIS MEDIDOS (Valores Próprios) ---")
for i, energia in enumerate(valores_proprios):
    print(f"Resultado de Medição Possível E{i+1}: {energia} eV")
print("----------------------------------------------------------\n")

print("--- POSIÇÕES MÁGICAS ALINHADAS (Vetores Próprios) ---")
print(vetores_proprios)
print("-----------------------------------------------------")
