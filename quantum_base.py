import numpy as np
from scipy.linalg import eigh

print("⚡ INICIANDO SIMULAÇÃO DE NÍVEIS DE ENERGIA QUÂNTICA ⚡\n")

# 1. Definir a matriz Hamiltoniana (H) do sistema (Matriz Hermitiana Real)
# Esta matriz descreve as forças e energias que atuam sobre a partícula
Hamiltoniana = np.array([[2.0, 0.5],
                         [0.5, -1.0]])

print("--- MATRIZ HAMILTONIANA (SISTEMA FÍSICO) ---")
print(Hamiltoniana)
print("--------------------------------------------\n")

# 2. CÁLCULO CIENTÍFICO REAL: Calcular os níveis de energia (Valores Próprios)
# A função 'eigh' resolve a equação quântica de uma só vez
niveis_energia, vetores_estado = eigh(Hamiltoniana)

# 3. Mostrar os resultados que um físico tradicional levaria horas a calcular no papel
print("--- RESULTADOS DA VANGUARDA ---")
for i, energia in enumerate(niveis_energia):
    print(f"Nível de Energia E{i+1}: {energia:.4f} eV")

print("\nVetores de Estado Correspondentes (Estrutura Quântica):")
print(vetores_estado)
print("-------------------------------")