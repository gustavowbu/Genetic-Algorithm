import random
import time
from agent import Agent
import flagnmonster
import gui

class FlagNMonsterAgent(Agent):
    type = "FlagNMonsterAgent"

    def create_random_position(self):
        l = bool(random.randint(0, 1)) if random.randint(0, 1) == 1 else None
        r = bool(random.randint(0, 1)) if random.randint(0, 1) == 1 else None
        d = random.randint(0, 3) if random.randint(0, 1) == 1 else None
        flag = random.randint(-2, 3) if random.randint(0, 1) == 1 else None
        monster = random.randint(-2, 3) if random.randint(0, 1) == 1 else None
        return {"l": l, "r": r, "d": d, "flag": flag, "monster": monster}

    def mutate(self, chance: float):
        if random.random() < (chance): # add state to policy
            position = self.create_random_position()
            #state = [position]
            movement = random.randint(0, 2)
            self.policy[[position]] = movement # self.policy[state] = movement

        if len(self.policy) != 0 and random.random() < (chance * chance): # remove state from policy
            state = random.choice(list(self.policy.states))
            self.policy.pop(state)

        if len(self.policy) != 0 and random.random() < (chance * chance): # add position to state
            i_state = random.randint(0, len(self.policy)-1) if len(self.policy) != 1 else 0
            if len(self.policy.states[i_state]) < self.memory_depth:
                position = self.create_random_position()

                self.policy.states[i_state].append(position)

        if random.random() < (chance * chance): # mutate default
            self.default = random.randint(0, 2)

        if len(self.policy) != 0 and random.random() < (chance * 0.5): # mutate random state
            i_state = random.randint(0, len(self.policy)-1) if len(self.policy) != 1 else 0
            position = self.create_random_position()
            movement = random.randint(0, 2)
            self.policy.states[i_state] = [position]
            self.policy.values[i_state] = movement

        if len(self.policy) != 0 and random.random() < (chance * 0.5): # mutate random position from random state
            i_state = random.randint(0, len(self.policy)-1) if len(self.policy) != 1 else 0
            len_state = len(self.policy.states[i_state])
            i_position = random.randint(0, len_state-1) if len_state != 1 else 0
            position = self.create_random_position()
            self.policy.states[i_state][i_position] = position

        if len(self.policy) != 0 and random.random() < chance: # mutate random sensor from random position from random state
            i_state = random.randint(0, len(self.policy)-1) if len(self.policy) != 1 else 0
            len_state = len(self.policy.states[i_state])
            i_position = random.randint(0, len_state-1) if len_state != 1 else 0
            sensor = random.choice(["l", "r", "d", "flag", "monster"])

            if random.randint(0, 1) == 0:
                sensor_value = None
            else:
                if sensor == "l":
                    sensor_value = bool(random.randint(0, 1))
                elif sensor == "r":
                    sensor_value = bool(random.randint(0, 1))
                elif sensor == "d":
                    sensor_value = random.randint(0, 3)
                elif sensor == "flag":
                    sensor_value = random.randint(-2, 3)
                elif sensor == "monster":
                    sensor_value = random.randint(-2, 3)

            self.policy.states[i_state][i_position][sensor] = sensor_value

        if len(self.policy) != 0 and random.random() < chance: # mutate movement from random state
            i_state = random.randint(0, len(self.policy)-1) if len(self.policy) != 1 else 0
            movement = random.randint(0, 2)
            self.policy.values[i_state] = movement

    def run(self, limit: int = None, gui: gui = None) -> int:
        flagnmonster.start_game()
        if gui != None:
            gui.update_grid()
            time.sleep(2)
        state = []
        position = flagnmonster.get_game_info()
        step = 0
        rewards = 0
        seen_positions = [flagnmonster.player]
        while step != limit: # limit the number of steps
            state = [position] + state
            if len(state) == self.memory_depth + 1:
                state.pop(-1)

            movement = self.get_movement(state)
            flagnmonster.move(movement)
            position = flagnmonster.get_game_info()
            if gui != None:
                gui.move_agent(position, flagnmonster.player_direction)
                time.sleep(2)

            if not flagnmonster.player in seen_positions:
                seen_positions.append(flagnmonster.player)
                rewards += 1

            if position in [1, -1]:
                #if position == 1:
                #    position = min(0.1, position - (0.15 * step))
                rewards += position
                break

            step += 1
        return rewards
