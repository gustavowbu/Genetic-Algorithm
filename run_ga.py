from genetic_algorithm import GeneticAlgorithm
from flagnmonster_agent import FlagNMonsterAgent

ga = GeneticAlgorithm(mutation_chance=0.1, n_moves=50, reproduction_type="crossover")
ga.verbose = True
ga.create_agents(FlagNMonsterAgent)
ga.run(n_gens=100, save_every_gen=True)
