# Fuzzy Logic for Autonomous Cleaning Robot

import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# ---------------- INPUT VARIABLES ----------------
# Dirt Level (0–10)
dirt = ctrl.Antecedent(np.arange(0, 11, 1), 'dirt')

# Obstacle Density (0–10)
obstacle = ctrl.Antecedent(np.arange(0, 11, 1), 'obstacle')

# ---------------- OUTPUT VARIABLES ----------------
# Cleaning Speed (0–100)
speed = ctrl.Consequent(np.arange(0, 101, 1), 'speed')

# Suction Power (0–100)
suction = ctrl.Consequent(np.arange(0, 101, 1), 'suction')

# ---------------- MEMBERSHIP FUNCTIONS ----------------
# Dirt
dirt['low'] = fuzz.trimf(dirt.universe, [0, 0, 5])
dirt['medium'] = fuzz.trimf(dirt.universe, [2, 5, 8])
dirt['high'] = fuzz.trimf(dirt.universe, [5, 10, 10])

# Obstacle
obstacle['low'] = fuzz.trimf(obstacle.universe, [0, 0, 5])
obstacle['medium'] = fuzz.trimf(obstacle.universe, [2, 5, 8])
obstacle['high'] = fuzz.trimf(obstacle.universe, [5, 10, 10])

# Speed
speed['slow'] = fuzz.trimf(speed.universe, [0, 0, 50])
speed['medium'] = fuzz.trimf(speed.universe, [25, 50, 75])
speed['fast'] = fuzz.trimf(speed.universe, [50, 100, 100])

# Suction
suction['low'] = fuzz.trimf(suction.universe, [0, 0, 50])
suction['medium'] = fuzz.trimf(suction.universe, [25, 50, 75])
suction['high'] = fuzz.trimf(suction.universe, [50, 100, 100])

# ---------------- RULES ----------------
rule1 = ctrl.Rule(dirt['low'] & obstacle['low'], (speed['fast'], suction['low']))
rule2 = ctrl.Rule(dirt['medium'] & obstacle['low'], (speed['medium'], suction['medium']))
rule3 = ctrl.Rule(dirt['high'] & obstacle['low'], (speed['slow'], suction['high']))

rule4 = ctrl.Rule(obstacle['high'], (speed['slow'], suction['medium']))
rule5 = ctrl.Rule(dirt['high'] & obstacle['high'], (speed['slow'], suction['high']))

# ---------------- CONTROL SYSTEM ----------------
control_system = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5])
simulation = ctrl.ControlSystemSimulation(control_system)

# ---------------- USER INPUT ----------------
print("\n--- Fuzzy Cleaning Control System ---")
dirt_input = float(input("Enter Dirt Level (0-10): "))
obstacle_input = float(input("Enter Obstacle Density (0-10): "))

# Set inputs
simulation.input['dirt'] = dirt_input
simulation.input['obstacle'] = obstacle_input

# Compute output
simulation.compute()

# Output results
print("\nRecommended Cleaning Speed:", round(simulation.output['speed'], 2))
print("Recommended Suction Power:", round(simulation.output['suction'], 2))