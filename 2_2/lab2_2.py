import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import ScalarFormatter
from scipy.interpolate import interp1d

print("=== ГРАФИК №2: ===")

x_control = np.array([0.5, 1.5, 2.5, 3.5]) 
y_control_upper = np.array([3.85, 3.5, 2.5, 2.1]) 
y_control_lower = np.array([1.0, 0.5, 1.0, 1.5]) 

f_upper = interp1d(x_control, y_control_upper, kind='cubic')
f_lower = interp1d(x_control, y_control_lower, kind='cubic')

x_smooth = np.linspace(x_control.min(), x_control.max(), 200) 
y_smooth_1 = f_upper(x_smooth)
y_smooth_2 = f_lower(x_smooth)

N_scatter_points = 150 
np.random.seed(42)

x_scatter = np.random.uniform(x_control.min(), x_control.max(), N_scatter_points)
y_upper_bounds = f_upper(x_scatter)
y_lower_bounds = f_lower(x_scatter)

# Генерация Y между верхней и нижней границей
y_scatter = np.array([
    np.random.uniform(y_l, y_u) 
    for y_l, y_u in zip(y_lower_bounds, y_upper_bounds)
])


plt.figure(2, figsize=(10, 6)) 
ax = plt.gca()

plt.xlim(0, 4.0) 
plt.ylim(0, 4.0) 

plt.scatter(
    x_scatter, 
    y_scatter, 
    s=8, color='gray', alpha=0.4,
    label='Массив данных'
)

plt.plot(x_smooth, y_smooth_1, label='Синяя линия', 
         color='blue', linewidth=3)

plt.plot(x_smooth, y_smooth_2, label='Красная линия', 
         color='red', linewidth=3)

major_ticks = np.arange(0, 4.01, 1) 
minor_ticks = np.arange(0, 4.01, 0.25)

ax.set_xticks(major_ticks)
ax.set_xticks(minor_ticks, minor=True)
ax.xaxis.set_minor_formatter(ScalarFormatter())
ax.tick_params(which='both', axis='x', rotation=0) 
ax.tick_params(which='minor', axis='x', labelsize=7, color='gray', labelbottom=True)
ax.tick_params(which='major', axis='x', labelsize=10, labelbottom=True)
ax.set_xlabel("Подпись оси OX", fontsize=12)

ax.set_yticks(major_ticks)
ax.set_yticks(minor_ticks, minor=True)
ax.set_yticklabels([f'{y:.0f}' for y in major_ticks], fontsize=10)
ax.tick_params(which='minor', axis='y', labelleft=False, length=2, width=0.3, color='gray')
ax.set_ylabel("Подпись оси OY", fontsize=12)

plt.title("Элементы изображения", fontsize=14)
plt.grid(which='major', linestyle='-', linewidth='0.5', color='black', alpha=0.7)
plt.grid(which='minor', linestyle=':', linewidth='0.5', color='gray', alpha=0.5)
plt.legend(loc='upper right')

plt.tight_layout() 
plt.show()