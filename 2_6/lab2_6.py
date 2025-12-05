import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import gaussian_kde
from mpl_toolkits.axes_grid1.inset_locator import inset_axes

print("=== ЗАДАНИЕ 6: СБОРНЫЙ ГРАФИК (6.1 – 6.3) ===")

# 1. Гистограмма и KDE (6.1)
plt.figure(1, figsize=(10, 6))

centers = [1.5, 3.0, 4.5, 6.0, 7.5]
heights = [0.25, 0.02, 0.19, 0.25, 0.1]

data = []
for center, height in zip(centers, heights):
    n_points = int(height * 1000)
    data.extend(np.random.normal(center, 0.3, n_points)) 
data = np.array(data)

n, bins, patches = plt.hist(data, bins=5, density=True, color="pink", alpha=0.6, linewidth=1)

kde = gaussian_kde(data)
x_new = np.linspace(min(data), max(data), 200)
y_smooth = kde(x_new)

plt.plot(x_new, y_smooth, color="red", linewidth=2)

plt.ylim(0, 0.30)
plt.xlim(0, 10)
plt.yticks([0.00, 0.05, 0.10, 0.15, 0.20, 0.25])
plt.xticks([0, 2, 4, 6, 8])
plt.xlabel("petal_length (6.1)")
plt.title("Гистограмма и KDE")

# 2. График со вставкой (Inset Plot) (6.2)
fig, ax = plt.subplots(num=2) 
fig.set_size_inches(6, 6)

x_inset = range(100)
y_inset = [i*2 for i in x_inset]

ax.plot(x_inset, y_inset)
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_title("График со вставкой (6.2)")

ax_inset = inset_axes(ax, width="30%", height="30%", loc='center right')
ax_inset.plot(x_inset, y_inset)
ax_inset.set_xlabel("x")
ax_inset.set_ylabel("y")

ax_inset.set_xticks([0, 100])
ax_inset.set_yticks([0, 200])

# 3. Два графика рядом (Subplots) (6.3)
x_sub = np.arange(0,100)
y1_sub = 2*x_sub
y2_sub = x_sub*x_sub

fig, axes = plt.subplots(1, 2, num=3, figsize=(10, 2))

axes[0].plot(x_sub, y1_sub, color='blue', linewidth=3)
axes[0].set_title(r'$y = 2x$')
axes[0].set_xlabel("x")

axes[1].plot(x_sub, y2_sub, color='red', linestyle='--')
axes[1].set_title(r'$y = x^2$')
axes[1].set_xlabel("x")

fig.suptitle("Два графика рядом (6.3)", y=1.05)
plt.tight_layout()

plt.show()