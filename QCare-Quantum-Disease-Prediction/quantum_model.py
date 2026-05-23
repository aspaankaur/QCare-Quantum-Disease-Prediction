"""
quantum_model.py — PennyLane VQC encoding and execution

Implements a 4-qubit variational quantum circuit (VQC) that encodes the first
four features of the patient feature vector as RY rotation angles, applies CNOT
entanglement, and returns the PauliZ expectation value on qubit 0.

The quantum signal is then combined with the classical probability to produce
the final risk score.
"""

import warnings

import numpy as np
import pennylane as qml

# ---------------------------------------------------------------------------
# Device — created once at module load time so the QNode can reference it.
# ---------------------------------------------------------------------------
dev = qml.device("default.qubit", wires=4)


# ---------------------------------------------------------------------------
# Task 6.1 — build_circuit
# ---------------------------------------------------------------------------
@qml.qnode(dev)
def build_circuit(feature_vector: list) -> float:
    """
    PennyLane QNode: encode the first 4 features as RY rotation angles,
    apply a chain of CNOT gates for entanglement, and return the PauliZ
    expectation value on qubit 0.

    Args:
        feature_vector: A list/array of at least 4 floats, all in [0.0, 1.0].
                        Only indices 0–3 are used.

    Returns:
        float: Expectation value of PauliZ on qubit 0, in [-1.0, 1.0].
    """
    # Encode features as RY rotation angles scaled by π
    for i in range(4):
        qml.RY(np.pi * feature_vector[i], wires=i)

    # Entanglement layer — linear chain of CNOT gates
    qml.CNOT(wires=[0, 1])
    qml.CNOT(wires=[1, 2])
    qml.CNOT(wires=[2, 3])

    # Measure the expectation value of PauliZ on qubit 0
    return qml.expval(qml.PauliZ(0))


# ---------------------------------------------------------------------------
# Task 6.2 — quantum_predict
# ---------------------------------------------------------------------------
def quantum_predict(feature_vector: list, classical_prob: float) -> float:
    """
    Run the VQC and return the combined quantum-classical risk score.

    The quantum expectation value (in [-1, 1]) is mapped to [0, 1] and then
    blended with the classical probability:

        quantum_signal = (expectation + 1.0) / 2.0
        risk_score     = 0.6 * classical_prob + 0.4 * quantum_signal

    If the circuit raises any exception the function falls back to returning
    ``classical_prob`` unchanged and emits a ``warnings.warn`` message.

    Args:
        feature_vector: A list/array of at least 4 floats in [0.0, 1.0].
        classical_prob: Classical model probability in [0.0, 1.0].

    Returns:
        float: Combined risk score clamped to [0.0, 1.0].
    """
    try:
        expectation = float(build_circuit(feature_vector))

        # Map expectation value from [-1, 1] → [0, 1]
        quantum_signal = (expectation + 1.0) / 2.0

        # Weighted combination of classical and quantum signals
        risk_score = 0.6 * classical_prob + 0.4 * quantum_signal

    except Exception as exc:  # noqa: BLE001
        warnings.warn(
            f"Quantum circuit execution failed ({exc!r}). "
            "Falling back to classical probability.",
            RuntimeWarning,
            stacklevel=2,
        )
        return float(classical_prob)

    # Clamp to [0.0, 1.0] to guard against floating-point edge cases
    return max(0.0, min(1.0, risk_score))
