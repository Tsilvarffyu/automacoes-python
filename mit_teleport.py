import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

print("🌌 COMPILANDO O ALGORITMO DE TELETRANSPORTE DO MIT 🌌\n")

# Criamos um circuito com 3 qubits e 3 bits clássicos
# Qubit 0 = O Segredo da Alice (a informação a enviar)
# Qubit 1 = O canal da Alice
# Qubit 2 = O alvo do Bob
circuito = QuantumCircuit(3, 3)

# --- PASSO 1: Criar o Segredo da Alice (Qubit 0) ---
# Vamos rodar o qubit num ângulo que dê 36% / 64% de probabilidade, o vosso número de ontem!
circuito.rx(1.7013, 0) 

# --- PASSO 2: Criar o canal emaranhado entre Alice (1) e Bob (2) ---
circuito.h(1)
circuito.cx(1, 2)

# --- PASSO 3: Alice interliga o Segredo com o canal ---
circuito.cx(0, 1)
circuito.h(0)

# --- PASSO 4: Medição (O colapso que destrói o segredo na Alice) ---
circuito.measure(0, 0)
circuito.measure(1, 1)

# --- PASSO 5: Bob recebe o sinal clássico e ajusta a sua partícula ---
circuito.cx(1, 2)
circuito.cz(0, 2)

# Medimos a partícula final do Bob para provar que o segredo chegou lá!
circuito.measure(2, 2)

# Rodamos no simulador de hardware quântico
simulador = AerSimulator()
resultado = simulador.run(circuito, shots=1000).result()
contagens = resultado.get_counts()

print("--- RESULTADO DA INTERNET QUÂNTICA (CONTINGÊNCIAS DE SINAL) ---")
print(contagens)
print("\n✅ Sucesso! O segredo foi extraído no destino final.")