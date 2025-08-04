class Policy():
    def __init__(self, policy = None, states: list = (), values: list = (), repr_type = "default"):
        if type(policy) == Policy:
            self.states = policy.states
            self.values = policy.values
        elif type(policy) == dict:
            self.states = list(policy.keys())
            self.values = list(policy.values())
        else:
            self.states = list(states)
            self.values = list(values)
        self.repr_type = repr_type

    def pop(self, state):
        index = self.states.index(state)
        self.states.pop(index)
        self.values.pop(index)

    def copy(self) -> 'Policy':
        copy_states = [[self.states[i][j].copy() for j in range(len(self.states[i]))] for i in range(len(self.states))]
        return Policy(states=copy_states, values=self.values.copy())

    def __or__(self, other: 'Policy'):
        result = Policy()
        other_states = other.states
        other_values = other.values
        for i in range(len(self.states)):
            state = self.states[i]
            if state in other.states:
                result[state] = other.values[other.states.index(state)]
                index = other_states.index(state)
                other_states.pop(index)
                other_values.pop(index)
            else:
                result[state] = self.values[i]
        for i in range(len(other_states)):
            result[other_states[i]] = other_values[i]
        return result

    def __len__(self):
        return len(self.values)

    def __getitem__(self, state: list):
        if type(state) != slice:
            value = None
            for istate in range(len(self.states)):
                if len(state) >= len(self.states[istate]):
                    new_state = [state[i].copy() for i in range(len(state))]
                    has_state = True
                    for iposition in range(len(self.states[istate])):
                        for sensor in state[0].keys():
                            if self.states[istate][iposition][sensor] == None:
                                new_state[iposition][sensor] = None
                        if new_state[iposition] != self.states[istate][iposition]:
                            has_state = False
                            break
                    if has_state:
                        value = self.values[istate]
                        break
            return value
        else:
            start = state.start
            stop = state.stop
            return Policy(states=self.states[start:stop], values=self.values[start:stop]).copy()

    def __setitem__(self, state, value):
        if not state in self.states:
            self.states.append(state)
            self.values.append(value)
        else:
            index = self.states.index(state)
            self.values[index] = value

    def __hash__(self):
        return hash((self.states, self.values))

    def __eq__(self, other):
        return isinstance(other, Policy) and self.states == other.states and self.values == other.values

    def __repr__(self):
        if self.repr_type == "default":
            repr = f"Policy(states={self.states}, values={self.values})"

        elif self.repr_type == "dict":
            repr = "{"
            for i in range(len(self.values)):
                repr += str(self.states[i])
                repr += ": "
                repr += str(self.values[i])
                repr += ", " if i != len(self.states) - 1 else ""
            repr += "}"
            repr = f"Policy(dict={repr})"

        elif self.repr_type == "python":
            repr = "{"
            for i in range(len(self.values)):
                repr += str(self.states[i])
                repr += ": "
                repr += str(self.values[i])
                repr += ", " if i != len(self.states) - 1 else ""
            repr += "}"

        return repr
