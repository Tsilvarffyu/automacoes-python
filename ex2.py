from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

print("🌀 CRIANDO UM ESTADO DE SUPERPOSIÇÃO NUM QUBIT 🌀\n")

# 1. Criar um circuito com 1 Qubit e 1 Bit Clássico (para registar a medição)
circuito = QuantumCircuit(1, 1)

# 2. Aplicar a Porta H (Hadamard). Esta porta coloca o qubit em superposição!
# É o equivalente a colocar a partícula na caixa a vibrar nas duas montanhas ao mesmo tempo.
circuito.h(0)

# 3. Medir o qubit (O ato de olhar que força o colapso!)
circuito.measure(0, 0)

# 4. Rodar a simulação 1000 vezes num simulador de hardware quântico
simulador = AerSimulator()
resultado = simulador.run(circuito, shots=1000).result()
contagens = resultado.get_counts()

print("--- RESULTADOS DAS 1000 MEDIÇÕES (COLAPSOS) ---")
print(contagens)
print("-----------------------------------------------")
