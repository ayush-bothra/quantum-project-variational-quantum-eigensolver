# Molecular Dissociation Simulation using VQE

## Overview
This repository contains a hybrid quantum-classical simulation framework for calculating the ground state energies of molecules, specifically Hydrogen (H2) and Lithium Hydride (LiH). The project utilizes the Variational Quantum Eigensolver (VQE) algorithm to model electron correlation and plot potential energy surfaces (dissociation curves) across various interatomic distances. 

To validate the accuracy of the quantum approach, the VQE results are actively benchmarked against a classical exact diagonalization method (NumPy Eigensolver).

## Project Structure
* `main.py`: The primary controller script. It defines the target molecules, iterates through bond lengths, executes the simulations, and handles data logging and plotting.
* `vqe_runner.py`: The pure execution engine. It accepts initialized quantum operators and executes both the classical baseline and the VQE quantum simulation.
* `utils.py`: Contains the `InitializeUtils` class, responsible for mapping chemistry problems to quantum states, applying active space transformations, and building the UCCSD ansatz.
* `molecule_setup.py`: Interfaces with the PySCF driver to calculate the physical electronic integrals of the target molecules.

## Outputs
Running the simulation will automatically generate the following files in the root directory:
* Data logs containing the bond lengths and corresponding energy states (`.csv`).
* High-resolution dissociation curve plots comparing the Exact and VQE energy levels (`.png`).

## Installation and Execution

1. Ensure you have Python 3.9 or higher installed (Python 3.12 is recommended).
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Execute the simulation:
   * **For Windows:**
     ```bash
     python main.py
     ```
   * **For Linux/Ubuntu/macOS:**
     ```bash
     python3 main.py
     ```

