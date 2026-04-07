from src.stat_engine import StatEngine
from src.monte_carlo import run_experiments
import json

with open("data/sample_salaries.json") as f:
    data = json.load(f)

engine = StatEngine(data)

print("Mean:", engine.get_mean())
print("Median:", engine.get_median())
print("Mode:", engine.get_mode())
print("Std Dev:", engine.get_standard_deviation())
print("Outliers:", engine.get_outliers())

print("\nMonte Carlo Simulation:\n")
run_experiments()