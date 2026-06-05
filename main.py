import numpy as np

# Geçiş matrisi
P = np.array([
    [0.8, 0.2],
    [0.3, 0.7]
])

# Satırlar 1 ediyor mu?
print("Satır toplamları:")
print(P.sum(axis=1))

# Başlangıç durumu
v = np.array([1.0, 0.0])

print("\nBaşlangıç:")
print(v)

# İterasyonlar
for step in range(1, 11):
    v = v @ P

    print(
        f"Adım {step}:",
        np.round(v, 4)
    )
    import matplotlib.pyplot as plt

v = np.array([1.0, 0.0])

state1 = []
state2 = []

for _ in range(30):
    state1.append(v[0])
    state2.append(v[1])

    v = v @ P

plt.figure(figsize=(10,6))

plt.plot(state1, label="State A")
plt.plot(state2, label="State B")

plt.title("Markov Chain Convergence")
plt.xlabel("Step")
plt.ylabel("Probability")

plt.legend()
plt.grid(True)

plt.show()