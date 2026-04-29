import matplotlib.pyplot as plt
import numpy as np

# 1. Create a range of x values
# np.linspace(start, stop, number_of_points)
x = np.linspace(-5, 5, 500)

# 2. Define the single equation: y = x * |x|
y = x * np.abs(x)

# 3. Create the plot
plt.figure(figsize=(8, 6))
plt.plot(x, y, label='y = x|x|', color='purple', linewidth=2)

# 4. Add styling to make it readable
plt.axhline(0, color='black', linewidth=1) # X-axis
plt.axvline(0, color='black', linewidth=1) # Y-axis
plt.grid(True, linestyle='--', alpha=0.6)
plt.title('Graph of y = x|x|')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()

# 5. Display the result
plt.show()