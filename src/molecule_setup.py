from qiskit_nature.units import DistanceUnit
from qiskit_nature.second_q.drivers import PySCFDriver
from typing import List

def create_molecule(symbols:List, distance:float, basis="sto3g"):
    """symbols will be a list of Elements: H, He, Li, etc
    distance is their bond length
    """
    driver = PySCFDriver(
        atom=f"{symbols[0]} 0 0 0; {symbols[1]} 0 0 {distance}", 
        basis=basis,
        charge=0, # neutral
        spin=0,
        unit=DistanceUnit.ANGSTROM
    )
    return driver

h2_driver = create_molecule(['H','H'], 0.735) # equilibrium bond length
""" This driver will create a ElectronicStructureProblem object
which can be used to simulate the hydrogen molecule
"""

problem = h2_driver.run()

# printing the internal Hamiltonian
""" This is the ElectronicEnergy Hamiltonian, Its able to generate
the second-quantized operator from the 1- and 2-body integrals 
which the classical computer can compute for us.
"""

Hamiltonian = problem.hamiltonian

coefficients = Hamiltonian.electronic_integrals
# print(coefficients.alpha)

""" second_q_op finds the second quantization, which is computable
and tracks the orbitals of the electrons for providing information.
The integrals recieved from this operation represent the KE of electrons.
"""

second_q_op = Hamiltonian.second_q_op()
# print(second_q_op)

""" Additional information that can be obtained from the
ElectronicStructureProblem object are as follows:
"""

# print(problem.molecule)
# print(problem.reference_energy)
# print(problem.num_particles)
# print(problem.num_spatial_orbitals)
# print(problem.basis) # MO = Molecular Orbital