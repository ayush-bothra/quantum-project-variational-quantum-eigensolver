from qiskit_algorithms import NumPyEigensolver, VQE

class VQERunner:
    def __init__(self, qubit_op, nr_energy, ansatz, estimator, optimizer):
        """
        A pure quantum solver engine. 
        It expects fully prepared quantum objects and has no dependencies on setup utilities.
        """
        self.qubit_op = qubit_op
        self.nr_energy = nr_energy
        self.ansatz = ansatz
        self.estimator = estimator
        self.optimizer = optimizer

    def solve_exact(self):
        """ The actual NumpyEigenSolver, the Minimum version
        has a few issues where the code clashes with qiskit 1.x
        and scipy versions, so here the manual way is used
        """
        ee = NumPyEigensolver(k=1)
        solution_classical = ee.compute_eigenvalues(self.qubit_op)
        total_energy = solution_classical.eigenvalues[0].real + self.nr_energy
        return total_energy

    def solve_quantum(self):
        """ Calculation of the quantum approximation for Hydrogen's ground
        state energy
        """
        vqe = VQE(self.estimator, self.ansatz, self.optimizer)
        solution_quantum = vqe.compute_minimum_eigenvalue(self.qubit_op)
        
        # Calculate total energy
        total_energy = solution_quantum.eigenvalue.real + self.nr_energy
        return total_energy

    def verify_accuracy(self, classical_energy, quantum_energy, threshold=1e-5):
        """Compares the two results."""
        difference = abs(classical_energy - quantum_energy)
        is_accurate = difference < threshold
        
        print(f"Exact Energy:  {classical_energy:.6f}")
        print(f"VQE Energy:    {quantum_energy:.6f}")
        print(f"Difference:    {difference:.2e}")
        print(f"Converged:     {is_accurate}")
        
        return is_accurate