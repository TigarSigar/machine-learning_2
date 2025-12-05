import matplotlib.pyplot as plt
import numpy as np

print("=== ЗАДАНИЕ №3: График функции y(x) = x^2 - x - 6 ===")

x_range = np.linspace(-5, 5, 200)

y_data = x_range**2 - x_range - 6

roots_x = np.array([-2, 3])
roots_y = np.array([0, 0])

plt.figure(3, figsize=(8, 6))
ax = plt.gca()

plt.plot(x_range, y_data, label=r'$y(x) = x^2 - x - 6$', color='blue', linewidth=2)

plt.scatter(roots_x, roots_y, color='red', s=70, zorder=5, label='Корни $y(x)=0$')

plt.title(r'График функции $y(x) = x^2 - x - 6$', fontsize=14)
plt.xlabel('$x$', fontsize=12)
plt.ylabel('$y$', fontsize=12)

plt.xlim(-5, 5)
plt.ylim(-8, 10)

plt.axhline(0, color='black', linewidth=0.8) 
plt.axvline(0, color='black', linewidth=0.5, linestyle='--')

plt.grid(True, linestyle='--', alpha=0.6)
plt.legend(loc='upper left')
plt.show()