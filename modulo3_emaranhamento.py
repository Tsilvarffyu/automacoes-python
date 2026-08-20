import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

print("🔗 LABORATÓRIO DO MIT: CRIAÇÃO DE EMARANHAMENTO REAL 🔗\n")

# 1. Criamos um circuito com 2 qubits
# O sistema nasce no estado puro, que significa '00' com 100% de certeza.
circuito = QuantumCircuit(2)

# 2. Aplicamos a Porta Hadamard no Qubit 0 (coloca-o em superposição)
circuito.h(0)

# 3. A MAGIA DO MÓDULO 3: Aplicamos a porta controlada CX (CNOT)
# Esta porta diz: 'Se o Qubit 0 for 1, inverte o Qubit 1. Se for 0, não faz nada.'
circuito.cx(0, 1)

# 4. Capturamos o vetor de estado final do sistema de duas partículas
estado_final = Statevector.from_instruction(circuito)

print("--- VETOR DE ESTADO DE DOIS QUBITS (O ESPAÇO DE HILBERT) ---")
# O .data extrai os números complexos das 4 linhas
for i, amplitude in enumerate(estado_final.data):
    # Formata o binário (00, 01, 10, 11) para vermos as opções
    opcao_binaria = format(i, '02b')
    print(f"Opção {opcao_binaria}: {amplitude.real:.4f}")
print("-----------------------------------------------------------")
