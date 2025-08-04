import random
from policy import Policy

class Agent():
    type = "Agent"
    evaluation = None

    def __init__(self, default: int = 0, policy: dict | None = None, memory_depth: int = 5, initial_mutation = 100):
        self.default = default # default movement when state is not in the agent's policy
        self.policy = Policy() if policy is None else Policy(policy=policy.copy()) # agent's policy
        self.memory_depth = memory_depth

        for i in range(initial_mutation):
            self.mutate(chance=0.71)

    def get_movement(self, state):
        movement = self.policy[state]
        return self.default if movement is None else movement

    def mutate(self, chance: float):
        pass

    def run(self) -> int:
        pass

    def evaluate(self, n_runs: int = 20, n_moves: int = 50):
        self.evaluation = 0
        for i in range(n_runs):
            self.evaluation += self.run(limit=n_moves)

    def reproduce(self, other: 'Agent'):
        p1i = len(self.policy) // 2
        p2i = len(other.policy) // 2

        p1 = self.policy[0:p1i]
        p2 = other.policy[p2i:-1]
        p3 = p1 | p2
        default = random.choice((self.default, other.default))
        child1 = type(self)(default=default, policy=p3, memory_depth=self.memory_depth, initial_mutation=0)

        p1 = self.policy[p1i:-1]
        p2 = other.policy[0:p2i]
        p3 = p1 | p2
        default = random.choice((self.default, other.default))
        child2 = type(self)(default=default, policy=p3, memory_depth=self.memory_depth, initial_mutation=0)
        return child1, child2

    def __repr__(self):
        return f"{self.type}(default={str(self.default)}, policy={str(self.policy)})\n   Evaluation: {self.evaluation}"

    def copy(self):
        return type(self)(default=self.default, policy=self.policy.copy(), memory_depth=self.memory_depth, initial_mutation=0)
