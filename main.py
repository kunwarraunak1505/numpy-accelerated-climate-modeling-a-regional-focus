import numpy as np
import matplotlib.pyplot as plt

# Define spatial grid (simplified regional model)
nx = 100  # Number of grid points in x-direction
ny = 100  # Number of grid points in y-direction
dx = 1000  # Grid spacing in meters
dy = 1000  # Grid spacing in meters

# Generate synthetic temperature data (replace with actual climate data)
temperature = np.random.rand(ny, nx) * 20 + 10  # Temperature in Celsius (10-30 degrees)

# Simulate simple heat diffusion (replace with a more sophisticated model)
alpha = 0.1  # Diffusion coefficient
dt = 1  # Time step (in hours)
nt = 10  # Number of time steps

temperature_new = np.copy(temperature)
for t in range(nt):
    for i in range(1, ny - 1):
        for j in range(1, nx - 1):
            temperature_new[i, j] = temperature[i, j] + alpha * dt * (
                (temperature[i + 1, j] - 2 * temperature[i, j] + temperature[i - 1, j]) / dy**2 +
                (temperature[i, j + 1] - 2 * temperature[i, j] + temperature[i, j - 1]) / dx**2
            )
    temperature = np.copy(temperature_new)


# Plotting the results
plt.figure(figsize=(10, 8))
plt.imshow(temperature, cmap='viridis', interpolation='nearest')
plt.colorbar(label='Temperature (°C)')
plt.title('Regional Temperature Distribution (Simplified Model)')
plt.xlabel('X (grid points)')
plt.ylabel('Y (grid points)')
plt.savefig('regional_temperature.png')
plt.show()

print("Simulation complete. Results saved to regional_temperature.png")