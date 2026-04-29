from qiskit_algorithms import VQE
import matplotlib.pyplot as plt
import numpy as np

from molecule_setup import create_h2_molecule
from utils import InitializeUtils

total_energy_points = []
bond_length = np.arange(0.2, 2.5, 0.15)

for BL in bond_length:
    h2_driver = create_h2_molecule(BL)
    problem = h2_driver.run()
    util = InitializeUtils(problem)

    qubit_op = util.create_second_q_op()
    uccsd_ansatz = util.create_uccsd_ansatz()
    vqe = VQE(util.estimator, uccsd_ansatz, util.optimizer)

    solution_quantum = vqe.compute_minimum_eigenvalue(qubit_op)
    total_energy_quantum = solution_quantum.eigenvalue.real + util.nr_energy
    total_energy_points.append(total_energy_quantum)


fig = plt.figure(figsize=(15, 10))
plt.plot(bond_length, total_energy_points, 'o-', label='VQE (UCCSD)', color='blue')
plt.title("H2 Dissociation Curve using VQE", fontsize=14)
plt.xlabel("Bond Length (Angstrom)", fontsize=12)
plt.ylabel("Total Energy (Hartree)", fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()
plt.savefig("h2_dissociation_curve.png", dpi=300)