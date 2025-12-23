import pulp

# Ініціалізація моделі
model = pulp.LpProblem("Maximize_Production", pulp.LpMaximize)

# Визначення змінних
L = pulp.LpVariable('Lemonade', lowBound=0, cat='Integer') # Кількість продукту Лимонад
F = pulp.LpVariable('Fruit_Juice', lowBound=0, cat='Integer')  # Кількість продукту Фруктовий сік

# Функція цілі (Максимізація кількості)
model += L + F

# Додавання обмежень
model += 2*L+1*F <=100, "Обмеження води"
model += 1*L<=50, "Обмеження цукру"
model += 1*L<=30, "Обмеження лимоного соку"
model += 2*F<=40, "Обмеження фруктового пюре"

# Розв'язання моделі
model.solve()

# Вивід результатів
print("Кількість лимонаду:", L.varValue)
print("Кількість фруктового соку:", F.varValue)
