import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

n_patients = 1000
arrival_rate = 5  # patients per hour

def simulate(n_doctors):
    arrival_times = np.cumsum(np.random.exponential(scale=1/arrival_rate, size=n_patients))
    treatment_times = np.random.normal(loc=0.5, scale=0.1, size=n_patients)

    doctor_available_time = np.zeros(n_doctors)
    waiting_times = []

    for i in range(n_patients):
        arrival = arrival_times[i]
        treatment = max(treatment_times[i], 0.1)

        doctor_idx = np.argmin(doctor_available_time)
        start_time = max(arrival, doctor_available_time[doctor_idx])

        wait = start_time - arrival
        finish_time = start_time + treatment

        doctor_available_time[doctor_idx] = finish_time
        waiting_times.append(wait)

    return np.array(waiting_times)

# Run two scenarios
waiting_3 = simulate(3)
waiting_5 = simulate(5)

def metrics(data):
    return {
        "mean": np.mean(data),
        "max": np.max(data),
        "late_pct": np.sum(data > 1) / len(data) * 100
    }

m3 = metrics(waiting_3)
m5 = metrics(waiting_5)

print("=== Scenario: 3 Doctors ===")
print(f"Average Wait: {m3['mean']:.2f} hrs")
print(f"Max Wait: {m3['max']:.2f} hrs")
print(f"% Waiting >1 hr: {m3['late_pct']:.2f}%")

print("\n=== Scenario: 5 Doctors ===")
print(f"Average Wait: {m5['mean']:.2f} hrs")
print(f"Max Wait: {m5['max']:.2f} hrs")
print(f"% Waiting >1 hr: {m5['late_pct']:.2f}%")

# Plot comparison
plt.hist(waiting_3, bins=30, alpha=0.5, label="3 Doctors")
plt.hist(waiting_5, bins=30, alpha=0.5, label="5 Doctors")

plt.title("Waiting Time Comparison")
plt.xlabel("Waiting Time (hours)")
plt.ylabel("Number of Patients")
plt.legend()

# Save image for GitHub
plt.savefig("comparison.png")

plt.show()