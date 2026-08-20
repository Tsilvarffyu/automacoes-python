
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_bloch_multivector

print("🔮 DESENHANDO A REALIDADE QUÂNTICA TRIDIMENSIONAL 🔮\n")

# 1. Criar o circuito com 1 qubit (sem medir para não colapsar a onda)
circuito = QuantumCircuit(1)

# 2. Aplicar a Porta Hadamard (coloca em superposição)
circuito.h(0)

# 3. Capturar o estado exato da partícula no espaço geométrico
estado = Statevector.from_instruction(circuito)

# 4. Desenhar a Esfera de Bloch oficial
plot_bloch_multivector(estado)
plt.show()
