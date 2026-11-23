
import random
import math

# Calculate number of conflicts
def calculate_conflicts(state):
    conflicts = 0

    for i in range(8):
        for j in range(i + 1, 8):

            # Same row conflict
            if state[i] == state[j]:
                conflicts += 1

            # Diagonal conflict
            elif abs(state[i] - state[j]) == abs(i - j):
                conflicts += 1

    return conflicts


# Display chessboard
def display_board(state):
    for row in range(8):
        for col in range(8):
            if state[col] == row:
                print(" Q ", end="")
            else:
                print(" . ", end="")
        print()


# Generate neighboring state
def generate_neighbor(state):
    new_state = state.copy()

    col = random.randint(0, 7)
    row = random.randint(0, 7)

    new_state[col] = row

    return new_state


# Simulated Annealing Algorithm
def simulated_annealing():

    # Generate random initial state
    state = [random.randint(0, 7) for _ in range(8)]

    print("\nINITIAL BOARD:")
    display_board(state)

    current_conflicts = calculate_conflicts(state)

    print("Initial Conflicts:", current_conflicts)

    T = 1000
    Tmin = 0.01
    cooling_rate = 0.95

    step = 1

    while T > Tmin:

        if current_conflicts == 0:
            return state

        new_state = generate_neighbor(state)

        new_conflicts = calculate_conflicts(new_state)

        delta = new_conflicts - current_conflicts

        # Accept better state
        if delta < 0:
            state = new_state
            current_conflicts = new_conflicts

        # Accept worse state with probability
        else:
            probability = math.exp(-delta / T)

            if random.random() < probability:
                state = new_state
                current_conflicts = new_conflicts

        print("\nStep:", step)
        print("Current Conflicts:", current_conflicts)

        step += 1

        T = T * cooling_rate

    if current_conflicts == 0:
        return state

    return None


# Main Program
print("8 QUEENS PROBLEM USING SIMULATED ANNEALING")

solution = None
attempt = 1

while solution is None:

    print("\nATTEMPT:", attempt)

    solution = simulated_annealing()

    attempt += 1


# Display final solution
print("\n========== SOLUTION FOUND ==========")

print("\nFINAL SOLVED BOARD:")
display_board(solution)

print("\nFinal Queen Positions:", solution)

print("Final Number of Conflicts:",
      calculate_conflicts(solution))

print("\nAll conflicts are solved!")
