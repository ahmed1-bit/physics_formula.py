# Physics Formula Solver - COS 101 Project
# This program displays five physics formulas,
# allows the user to choose one, enter values, and get the result.

import math

def calculate_speed():
    print("\nFormula:  v = d / t")
    d = float(input("Enter distance (meters): "))
    t = float(input("Enter time (seconds): "))
    print(f"Speed = {d / t} m/s\n")

def calculate_pressure():
    print("\nFormula:  P = F / A")
    F = float(input("Enter force (Newtons): "))
    A = float(input("Enter area (m^2): "))
    print(f"Pressure = {F / A} Pascals\n")

def calculate_work():
    print("\nFormula:  W = F × d")
    F = float(input("Enter force (Newtons): "))
    d = float(input("Enter distance (meters): "))
    print(f"Work Done = {F * d} Joules\n")

def calculate_density():
    print("\nFormula:  Density = mass / volume")
    m = float(input("Enter mass (kg): "))
    v = float(input("Enter volume (m^3): "))
    print(f"Density = {m / v} kg/m^3\n")

def calculate_frequency():
    print("\nFormula:  f = 1 / T")
    T = float(input("Enter time period (seconds): "))
    print(f"Frequency = {1 / T} Hz\n")

# Menu dictionary linking numbers to functions
formulas = {
    "1": ("Speed (v = d/t)", calculate_speed),
    "2": ("Pressure (P = F/A)", calculate_pressure),
    "3": ("Work Done (W = Fd)", calculate_work),
    "4": ("Density (ρ = m/V)", calculate_density),
    "5": ("Frequency (f = 1/T)", calculate_frequency)
}

while True:
    print("\n=========== PHYSICS FORMULA SOLVER ===========")
    for key, value in formulas.items():
        print(f"{key}. {value[0]}")
    print("6. Exit")

    choice = input("Choose a formula (1–6): ")

    if choice in formulas:
        formulas[choice][1]()   # call the function
    elif choice == "6":
        print("Thanks for using the Physics Solver. Goodbye!")
        break
    else:
        print("Invalid option! Please choose a number")
