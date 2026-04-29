from qiskit_nature.second_q.circuit.library import HartreeFock, UCCSD
from qiskit_algorithms.optimizers import COBYLA
from qiskit.primitives import StatevectorEstimator
from qiskit_nature.second_q.mappers import JordanWignerMapper
from qiskit_nature.second_q.transformers import ActiveSpaceTransformer

class InitializeUtils:
    def __init__(self, problem):
        """ Defining general terms required for calculations:
        """
        self.problem = problem
        self.nr_energy = problem.nuclear_repulsion_energy
        self.mapper = JordanWignerMapper()

        """ Defining the optimizer and the estimator for calculation
        of the energy levels (eigenvalues) of Hydrogen molecule
        """

        self.optimizer = COBYLA(maxiter=1000)
        self.estimator = StatevectorEstimator()

    def create_hk_state(self):
        """ Generating the Hartree-Fock intial state for VQE 
        calculations. This is paired with UCCSD to define a 
        physically motivated quantum structure/state
        """
        return HartreeFock(
            self.problem.num_spatial_orbitals,
            self.problem.num_particles,
            self.mapper
        )

    def create_uccsd_ansatz(self):
        hk_state = self.create_hk_state()
        return UCCSD(
            self.problem.num_spatial_orbitals,
            self.problem.num_particles,
            self.mapper,
            initial_state=hk_state
        )

    def create_second_q_op(self):
        Hamiltonian = self.problem.hamiltonian
        return self.mapper.map(Hamiltonian.second_q_op())

    def transform_q(self, num_e, num_s_p):
        transformer = ActiveSpaceTransformer(
            num_electrons=num_e,
            num_spatial_orbitals=num_s_p
            )
        self.problem = transformer.transform(self.problem)
        self.nr_energy = sum(self.problem.hamiltonian.constants.values())
        return self.problem
        