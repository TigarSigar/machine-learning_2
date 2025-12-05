import matplotlib.pyplot as plt
import numpy as np

print("=== ЗАДАНИЕ 5: СБОРНЫЙ ГРАФИК (ОБНОВЛЕННЫЙ 5.1 – 5.9) ===")

x = ['Java', 'Python', 'PHP', 'JavaScript', 'C#', 'C++']
popularity_bar = [22.2, 17.6, 8.8, 8, 7.7, 6.7]
x_pos = [i for i, _ in enumerate(x)]
popularity_pie = [31.3, 24.8, 12.4, 11.3, 10.8, 9.4] 
w_variable_width = [0.1, 0.2, 0.3, 1.0, 0.2, 0.3] 

n_groups_group = 5
men_means = (22, 30, 33, 30, 26)
women_means = (25, 32, 30, 35, 29)
index_group = np.arange(n_groups_group)
bar_width_group = 0.35

def add_labels(x_labels, y_values):
    """Добавляет подписи значений над столбцами."""
    for i in range(len(x_labels)):
        # x-координата i, y-координата y[i]
        plt.text(i, y_values[i], y_values[i], ha='center', va='bottom')

# 1. Вертикальная столбчатая диаграмма (5.1)
plt.figure(1, figsize=(6, 5))
plt.bar(x_pos, popularity_bar, color='blue')
plt.xlabel("Languages ")
plt.ylabel("Popularity")
plt.title("PopularitY of Programming Language\n" + "Worldwide, Oct 2017 compared to a year ago (5.1)")
plt.xticks(x_pos, x)
plt.minorticks_on()
plt.grid(which='major', linestyle='-', linewidth='0.5', color='red')
plt.grid(which='minor', linestyle=':', linewidth='0.5', color='black')

# 2. Горизонтальная столбчатая диаграмма (5.2)
plt.figure(2, figsize=(6, 5))
plt.barh(x_pos, popularity_bar, color='green')
plt.ylabel("Languages ")
plt.xlabel("Popularity")
plt.title("PopularitY of Programming Language\n" + "Worldwide, Oct 2017 compared to a year ago (5.2)")
plt.yticks(x_pos, x)
plt.minorticks_on()
plt.grid(which='major', linestyle='-', linewidth='0.5', color='red')
plt.grid(which='minor', linestyle=':', linewidth='0.5', color='black')

# 3. Вертикальная диаграмма с разными цветами (5.3)
plt.figure(3, figsize=(6, 5))
plt.bar(x_pos, popularity_bar, color=['red', 'black', 'green', 'blue', 'yellow', 'cyan'])
plt.xlabel("Languages ")
plt.ylabel("Popularity")
plt.title("PopularitY of Programming Language\n" + "Worldwide, Oct 2017 compared to a year ago (5.3)")
plt.xticks(x_pos, x)
plt.minorticks_on()
plt.grid(which='major', linestyle='-', linewidth='0.5', color='red')
plt.grid(which='minor', linestyle=':', linewidth='0.5', color='black')

# 4. Вертикальная диаграмма с подписями (5.4)
plt.figure(4, figsize=(6, 5))
plt.bar(x_pos, popularity_bar, color='blue')
add_labels(x, popularity_bar)
plt.xlabel("Languages ")
plt.ylabel("Popularity")
plt.title("PopularitY of Programming Language\n" + "Worldwide, Oct 2017 compared to a year ago (5.4)")
plt.xticks(x_pos, x)
plt.minorticks_on()
plt.grid(which='major', linestyle='-', linewidth='0.5', color='red')
plt.grid(which='minor', linestyle=':', linewidth='0.5', color='black')

# 5. Столбчатая диаграмма с переменной шириной (5.5)
plt.figure(5, figsize=(6, 5))
plt.bar(x_pos, popularity_bar, color='blue', width=w_variable_width) 
plt.xlabel("Languages ")
plt.ylabel("Popularity")
plt.title("PopularitY of Programming Language\n" + "Worldwide, Oct 2017 compared to a year ago (5.5)")
plt.xticks(x_pos, x)
plt.minorticks_on()
plt.grid(which='major', linestyle='-', linewidth='0.5', color='red')
plt.grid(which='minor', linestyle=':', linewidth='0.5', color='black')

# 6. Групповая столбчатая диаграмма (5.6)
fig, ax = plt.subplots(num=6, figsize=(6, 5))
opacity = 0.8
rects1 = ax.bar(index_group, men_means, bar_width_group, alpha=opacity, color='g', label='Men')
rects2 = ax.bar(index_group + bar_width_group, women_means, bar_width_group, alpha=opacity,color='r', label='Women')
ax.set_xlabel('Person ')
ax.set_ylabel('Scores')
ax.set_title('Scores by person (5.6)')
ax.set_xticks(index_group + bar_width_group / 2)
ax.set_xticklabels(('G1', 'G2', 'G3', 'G4', 'G5'))
ax.legend()
plt.tight_layout()

# 7. Простая круговая диаграмма (5.7)
plt.figure(7, figsize=(6, 6))
explode_7 = (0.1, 0, 0, 0, 0, 0)
plt.pie(popularity_pie, 
        labels=x, 
        explode=explode_7, 
        autopct='%1.1f%%', 
        shadow=True, 
        wedgeprops={'edgecolor': 'black', 'linewidth': 1}, 
        startangle=130)


# 8. Круговая диаграмма (5.8)
plt.figure(8, figsize=(8, 6))
explode_8 = (0.2, 0, 0, 0, 0, 0.1)
plt.title("PopularitY of Programming Language\n" + "Worldwide, Oct 2017 compared to a year ago",
          bbox={'facecolor': 'lightgray', 'edgecolor': 'black', })
plt.pie(popularity_pie, 
        labels=x, 
        explode=explode_8, 
        autopct='%1.1f%%', 
        shadow=True, 
        wedgeprops={'edgecolor': 'black', 'linewidth': 1}, 
        startangle=130)
plt.gca().set_aspect('auto')

plt.show()