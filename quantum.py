import pennylane as qml

dev = qml.device("default.qubit", wires=2)

@qml.qnode(dev)
def quantum_circuit(fever, breath):

    qml.RX(fever, wires=0)

    qml.RY(breath, wires=1)

    qml.CNOT(wires=[0,1])

    return qml.expval(qml.PauliZ(0))