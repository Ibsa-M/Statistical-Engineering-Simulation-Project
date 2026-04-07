import random

CRASH_PROBABILITY = 0.045

def simulate_crashes(days: int):
    crashes = 0

    for _ in range(days):
        if random.random() < CRASH_PROBABILITY:
            crashes += 1

    simulated_probability = crashes / days
    return crashes, simulated_probability


def run_experiments():
    for days in [30, 365, 10000]:
        crashes, prob = simulate_crashes(days)
        print(f"Days: {days}")
        print(f"Crashes: {crashes}")
        print(f"Simulated Probability: {prob:.5f}")
        print("-" * 30)