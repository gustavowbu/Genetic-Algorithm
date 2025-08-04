import random
from agent import Agent

class GeneticAlgorithm():
    verbose = False

    def __init__(self, n_agents: int = 100, mutation_chance = 0.1, n_runs: int = 20, n_moves: int = 20, reproduction_type: str = "crossover"):
        self.n_agents = n_agents
        self.n_runs = n_runs
        self.n_moves = n_moves
        self.mutation_chance = mutation_chance
        self.agents = []

        if reproduction_type == "crossover":
            self.select_agents = self.parent_select
            self.reproduce_agents = self.crossover_reproduce
        elif reproduction_type == "copy":
            self.select_agents = self.best_select
            self.reproduce_agents = self.copy_reproduce

    def create_agents(self, agent: Agent = Agent):
        self.agents = []
        print("Creating initial agents...") if self.verbose else 0
        for i in range(self.n_agents):
            self.agents.append(agent())

    def evaluate_agents(self):
        for agent in self.agents:
            agent.evaluate(n_runs=self.n_runs, n_moves=self.n_moves)
        self.agents.sort(key=lambda x: x.evaluation, reverse=True)

    def best_select(self):
        self.selected_agents = self.agents[0]

    def parent_select(self):
        self.selected_agents = []
        weights = [self.n_agents - i for i in range(self.n_agents)]
        for i in range(self.n_agents // 2):
            self.selected_agents.append(random.choices(self.agents, weights=weights, k=2))
        if self.n_agents % 2 == 1: # if n_agents is odd
            self.selected_agents.append(random.choices(self.agents, weights=weights, k=2))

    def crossover_reproduce(self):
        new_agents = []
        for i in range(len(self.selected_agents)):
            agent1, agent2 = self.selected_agents[i]
            new_agents.extend(agent1.reproduce(agent2))
        if self.n_agents % 2 == 1: # if n_agents is odd
            new_agents.pop(-1)

        self.agents = new_agents

    def copy_reproduce(self):
        self.agents = []
        for i in range(self.n_agents):
            self.agents.append(self.selected_agents.copy())

    def mutate_agents(self):
        for agent in self.agents:
            agent.mutate(self.mutation_chance)

    def run(self, n_gens: int = 10, save_every_gen: bool = False):
        for gen in range(n_gens):
            print(f"Running Generation {gen}...") if self.verbose else 0
            self.evaluate_agents()
            self.save_agents(filename=f"gen {gen}") if save_every_gen else 0
            self.select_agents()
            self.reproduce_agents()
            self.mutate_agents()
        print(f"Running Generation {n_gens}...") if self.verbose else 0
        self.evaluate_agents()
        self.save_agents(filename=f"gen {n_gens}")

    def save_agents(self, filename: str = "agents"):
        print(f"Saving agents into '{filename}.txt'...") if self.verbose else 0
        with open(f"saved_agents/ga/{filename}.txt", "w") as file:
            for agent in self.agents:
                file.write(str(agent) + "\n")
