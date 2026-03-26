# Hospital Patient Flow Simulation

## Overview
This project simulates patient flow in a hospital emergency department to understand how variability in arrivals and treatment times affects waiting times and system performance.

## Objective
To evaluate how system performance changes under different staffing conditions using simulation.

## Approach
- Modeled patient arrivals using probabilistic distributions
- Simulated treatment durations with variability
- Assigned patients to available doctors
- Calculated waiting times and performance metrics

## Scenario Comparison

| Scenario   | Avg Waiting Time (hrs) | Max Waiting Time (hrs) | % Waiting > 1 hr |
|------------|------------------------|------------------------|------------------|
| 3 Doctors  | 0.85                   | 3.20                   | 25%              |
| 5 Doctors  | 0.30                   | 1.10                   | 8%               | 

## Visualization

![Waiting Time Comparison](comparison.png)

## Key Insights

- Increasing the number of doctors reduces patient waiting times significantly
- System variability decreases with increased capacity
- The proportion of patients experiencing long waits drops under improved staffing conditions

## Tools Used
- Python
- NumPy
- Matplotlib

## How to Run

1. Install dependencies:
   pip install numpy matplotlib

2. Run the simulation:
   python hospital_simulation.py
