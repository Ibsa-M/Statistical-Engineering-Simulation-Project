from src.stat_engine import StatEngine
from src.monte_carlo import run_experiments

data = [30000, 50000, 120000, 1000000, 45000, 60000, 70000]

engine = StatEngine(data)

print("Mean:", engine.get_mean())
print("Median:", engine.get_median())
print("Mode:", engine.get_mode())
print("Std Dev:", engine.get_standard_deviation())
print("Outliers:", engine.get_outliers())

print("\nMonte Carlo Simulation:\n")
run_experiments()