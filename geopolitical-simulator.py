import random
import time
import os

class Country:
    def __init__(self, name, population, gdp, stability, military):
        self.name = name
        self.population = population
        self.gdp = gdp
        self.stability = stability
        self.military = military

    def simulate_turn(self):
        # --- POPULATION ---
        self.population *= 1.01

        # --- ECONOMY ---
        base_growth = 0.02
        stability_bonus = (self.stability - 50) / 100

        if 40 <= self.military <= 70:
            military_effect = 0.01
        else:
            military_effect = -0.02

        total_growth = base_growth + stability_bonus + military_effect
        self.gdp *= (1 + total_growth)

        # --- STABILITY ---
        self.stability += random.randint(-2, 2)
        self.stability = max(0, min(100, self.stability))

        # --- MILITARY ---
        if self.gdp > 500:
            military_change = random.randint(-1, 2)
        else:
            military_change = random.randint(-3, 1)

        self.military += military_change
        self.military = max(0, min(100, self.military))

        # --- MILITARY COST ---
        self.gdp *= 1 - (self.military / 1000)

        if self.gdp < 50:
            self.gdp = 50

    def report(self):
        print(f"Country: {self.name}")
        print(f"Population: {int(self.population)}")
        print(f"GDP: ${int(self.gdp)} billion")
        print(f"Stability: {self.stability}%")
        print(f"Military: {self.military}/100")
        print("-" * 30)


# --- Simulation ---

countries = [
    Country("China", 45_000_000, 1000, 75, 70),
    Country("Eua", 30_000_000, 800, 60, 80),
    Country("Russia", 25_000_000, 600, 45, 85),
]

turn = 1

while True:
    print(f"\n🌍 Year {turn}")
    print("Simulating world events...\n")
    time.sleep(1)

    for country in countries:
        country.simulate_turn()
        country.report()

    turn += 1
    input("Press ENTER to advance to next year...")
    os.system("clear")
   
