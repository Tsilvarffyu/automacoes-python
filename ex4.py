import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

print("🚀 PROTOCOLO DE ELITE: TELETRANSPORTE QUÂNTICO 🚀\n")

# Criamos um circuito com 3 qubits:
# Qubit 0 = A informação que queremos enviar (o segredo)
# Qubit 1 = A partícula da Alice (emissora)
# Qubit 2 = A partícula do Bob (recetor)
# E 2 bits clássicos para enviar os resultados da medição
circuito = QuantumCircuit(3, 2)

# --- PASSO 1: Preparar o Segredo (Qubit 0) ---
# Vamos rodar o qubit 0 num ângulo específico (ex: 45 graus) para criar um estado único
circuito.rx(np.pi/4, 0) 

# --- PASSO 2: Criar o Canal Emaranhado entre Alice (1) e Bob (2) ---
circuito.h(1)
circuito.cx(1, 2) # Agora o qubit 1 e 2 estão conectados pelo tecido do universo

# --- PASSO 3: Alice faz a medição do Segredo com a sua Partícula ---
circuito.cx(0, 1)
circuito.h(0)
circuito.measure(0, 0)
circuito.measure(1, 1)

print("✅ Algoritmo quântico estruturado com sucesso no espaço de Hilbert!")
print("Circuito pronto para ser enviado para um computador quântico real.")
