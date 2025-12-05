import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

print("=== ЛАБОРАТОРНАЯ РАБОТА 2: ИСПРАВЛЕННЫЕ ГРАФИКИ 1-6 ===")

x_common = np.arange(10, 51, 5)
y_line_A = x_common * 1.5 + 5
y_line_B = 80 - x_common
y_line_C = x_common * 0.8 + 20

# ГРАФИК 1: Draw a line
plt.figure(1, figsize=(6, 4))
plt.plot(x_common, y_line_A)
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("1. Draw a line")
plt.grid(True)
print("-> График 1 построен.")



# ГРАФИК 2: Two or more lines with different widths and colors with suitable legends
x_data_2 = np.array([10, 15, 20, 25, 30,])
y_data_2_1 = np.array([20, 30, 40, 25, 10])
y_data_2_2 = np.array([40, 25, 10, 20, 30])

plt.figure(2, figsize=(6, 4))
plt.plot(x_data_2, y_data_2_1, color='blue', linewidth=3, label='line1-width-3')
plt.plot(x_data_2, y_data_2_2, color='red', linewidth=5, label='line2-width-5')

plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.title("2. Two or more lines with different widths and colors with suitable legends")
plt.legend(loc='upper right')
plt.grid(True)
print("-> График 2 построен.")


# ГРАФИК 3: Plot with two or more lines with different styles
plt.figure(3, figsize=(6, 4))
plt.plot(x_data_2, y_data_2_1, linestyle='--', color='blue', label='line1-dotted')
plt.plot(x_data_2, y_data_2_2, linestyle='-.', color='red', label='line2-dashed')

plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.title("3. Plot with two or more lines with different styles")
plt.legend()
plt.grid(True)
print("-> График 3 построен.")


# ГРАФИК 4: Display marker
x_data_2 = np.array([1, 4, 5, 6, 7])
y_data_2_1 = np.array([2, 6, 3, 6, 3])

plt.figure(4, figsize=(6, 4))
plt.plot(x_data_2, y_data_2_1, 'rD-', markersize=8, label='Marker with line')

plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.title("4. Display marker")
plt.legend(loc='upper right')
plt.grid(True)
print("-> График 4 построен.")


# ГРАФИК 5: Untitled
plt.figure(5, figsize=(8, 6))

x_data_scatter = np.arange(11)
y_base = np.array([0, 0, 0, 5, 5, 10, 17, 17, 20, 20, 20], dtype=float)

y_circle = np.array([0, 0, 0, 2, 6, 6, 11, 20, 20, 21, 21], dtype=float)
y_circle[[ 0, 1, 2, 5, 8, 10]] = np.nan
y_circle += 0.2

y_star = y_base.copy()
y_star[[0, 1, 4, 7, 9, 10]] = np.nan

plt.plot(
    x_data_scatter,
    y_star,    
    marker='*',            
    linestyle='',        
    markersize=10,
    color='blue',
)

plt.plot(
    x_data_scatter,
    y_circle,
    marker='o',            
    linestyle='',           
    markersize=10,         
    color='red',
)

plt.title("5. Untitled")
plt.grid(True)
print("-> График 5 построен.")

# ГРАФИК 6: Closing stock value of Alphabet Inc.
dates = pd.to_datetime(['2016-10-03', '2016-10-04', '2016-10-05', '2016-10-06', '2016-10-07'])
closing_values = np.array([772.5, 776.2, 776.5, 776.8, 775.1])

plt.figure(6, figsize=(8, 5))
plt.plot(dates, closing_values, marker='o', linestyle='-', color='red', linewidth=2)
plt.xlabel("Date")
plt.ylabel("Closing Value")
plt.title("6. Closing stock value of Alphabet Inc.")
plt.xticks(rotation=45)
plt.ylim(772.5, 777.0)
plt.grid(True)

for i, (date, value) in enumerate(zip(dates, closing_values)):
    plt.text(date, value + 0.1, f'{value:.1f}', ha='center', fontsize=8)

plt.tight_layout()
print("-> График 6 построен.")

plt.show()