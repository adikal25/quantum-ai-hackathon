from __future__ import annotations

from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector


def bell_state_probabilities() -> dict[str, float]:
    circuit = QuantumCircuit(2)
    circuit.h(0)
    circuit.cx(0, 1)
    state = Statevector.from_instruction(circuit)
    probabilities = state.probabilities_dict()
    return {state: float(prob) for state, prob in probabilities.items()}


def run() -> dict[str, float]:
    probabilities = bell_state_probabilities()
    print("Local Qiskit Bell-state simulator baseline:")
    for bitstring, probability in sorted(probabilities.items()):
        print(f"{bitstring}: {probability:.3f}")
    return probabilities


if __name__ == "__main__":
    run()
