import numpy as np
from molecule_setup import create_molecule
from utils import InitializeUtils
from vqe_runner import VQERunner
import pandas as pd
import matplotlib.pyplot as plt

targets = {
    "H2": {"symbols": ["H", "H"], "range": np.arange(0.2, 2.5, 0.15)},
    "LiH": {"symbols": ["Li", "H"], "range": np.arange(0.8, 4.0, 0.2)}
}

for molecule_name, config in targets.items():
    print(f"\n========== Starting calculations for {molecule_name} ==========")
    symbols = config["symbols"]
    distances = config["range"]

    exact_energies = []
    vqe_energies = []

    for dist in distances:
        driver = create_molecule(symbols, dist)
        problem = driver.run()

        util = InitializeUtils(problem)

        if molecule_name == "LiH":
            util.transform_q(2, 2)

        qubit_op = util.create_second_q_op()
        ansatz = util.create_uccsd_ansatz()

        runner = VQERunner(
            qubit_op=qubit_op,
            nr_energy=util.nr_energy,
            ansatz=ansatz,
            estimator=util.estimator,
            optimizer=util.optimizer
        )

        exact = runner.solve_exact()
        vqe_res = runner.solve_quantum()
        

        exact_energies.append(exact)
        vqe_energies.append(vqe_res)

        print(f"Dist: {dist:.2f}Å | Exact: {exact:.4f} | VQE: {vqe_res:.4f}")
    
        # runner.verify_accuracy(exact, vqe_res)
    print(f"minimum ground state energy is: {min(vqe_energies)}")

    print(f"--- Finished {molecule_name} ---")
    df = pd.DataFrame({
        "Bond_Length": distances,
        "Exact_Energy": exact_energies,
        "VQE_Energy": vqe_energies
    })
    csv_filename = f"~/quantum-project-variational-quantum-eigensolver/data/{molecule_name}_data.csv"
    df.to_csv(csv_filename, index=False)
    print(f"Saved raw data to {csv_filename}")

    fig = plt.figure(figsize=(12, 8))
    plt.plot(distances, exact_energies, 'k--', label='Exact (NumPy)')
    plt.plot(distances, vqe_energies, 'o-', label='VQE (UCCSD)', color='blue')
    plt.title(f"{molecule_name} Dissociation Curve", fontsize=14)
    plt.xlabel("Bond Length (Angstrom)", fontsize=12)
    plt.ylabel("Total Energy (Hartree)", fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    plot_filename = f"{molecule_name}_dissociation_curve.png"
    plt.savefig(plot_filename, dpi=300)
    

    plt.close(fig)
    print(f"Saved plot to {plot_filename}\n")