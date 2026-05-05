# Дані для розрахунку (Варіант 19 -> Тип 4)
# Outlook = Sunny, Humidity = Normal, Wind = Strong

# 1. Апріорні ймовірності (P(c))
p_yes = 9/14
p_no = 5/14

# 2. Умовні ймовірності для 'Yes' (дані з таблиць на фото)
p_sunny_yes = 2/9
p_normal_yes = 6/9
p_strong_yes = 3/9

# 3. Умовні ймовірності для 'No' (дані з таблиць на фото)
p_sunny_no = 3/5
p_normal_no = 1/5
p_strong_no = 3/5

# Розрахунок ймовірності для "Yes"
prob_yes = p_sunny_yes * p_normal_yes * p_strong_yes * p_yes

# Розрахунок ймовірності для "No"
prob_no = p_sunny_no * p_normal_no * p_strong_no * p_no

# Нормалізація (переведення у відсотки)
total_prob = prob_yes + prob_no
p_final_yes = (prob_yes / total_prob) * 100
p_final_no = (prob_no / total_prob) * 100

print(f"Ймовірність 'Yes' (Гра відбудеться): {p_final_yes:.2f}%")
print(f"Ймовірність 'No' (Гри не буде): {p_final_no:.2f}%")

if p_final_yes > p_final_no:
    print("\nВисновок: ТАК, матч відбудеться.")
else:
    print("\nВисновок: НІ, матч не відбудеться.")