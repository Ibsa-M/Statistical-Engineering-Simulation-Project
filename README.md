# 📊 Statistical Engineering & Simulation Engine

## 🚀 Project Overview
This project implements a pure Python statistical engine built entirely from scratch using only standard libraries. It processes raw numerical data, computes statistical measures, detects outliers, and performs Monte Carlo simulations to demonstrate the Law of Large Numbers (LLN).

The system is designed with strong software engineering practices, including modular architecture, error handling, and unit testing.

## 🧠 Features

### 1. Central Tendency
- Mean
- Median (handles even and odd datasets)
- Mode (supports multimodal distributions)

### 2. Dispersion
- Variance (Population & Sample)
- Standard Deviation

### 3. Outlier Detection
- Identifies values beyond a configurable number of standard deviations

### 4. Monte Carlo Simulation
- Simulates server crash probability
- Demonstrates convergence using the Law of Large Numbers


## 📐 Mathematical Logic

### Variance

**Population Variance:**
σ² = Σ(x - μ)² / n

**Sample Variance (Bessel’s Correction):**
s² = Σ(x - x̄)² / (n - 1)

Why Bessel’s Correction?
It corrects bias in estimating population variance from a sample.


### Median Logic
- Sort dataset
- Odd length → middle value
- Even length → average of two middle values

## 🛠️ Project Structure
