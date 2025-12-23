import matplotlib.pyplot as plt
import numpy as np
import scipy.integrate as spi
import random

# Визначення функції
def f(x):
    return x ** 2

def monte_carlo_integral(f, a, b, num_experiments):
    max_y = f(b)
    count = 0

    for _ in range(num_experiments):
        x = random.uniform(a, b)
        y = random.uniform(0, max_y)

        if y<=f(x):
            count += 1

    rectangle_area = (b-a)*max_y
    return rectangle_area*(count/num_experiments)

if __name__ == "__main__":
    a = 0
    b = 2
    # Обчислення інтеграла
    result_integral, error = spi.quad(f, a, b)
    print(f"SciPy (quad) result: {result_integral:.8f}\n")

    print("| Num_points | Monte-Carlo | Error   |")
    print("|------------|-------------|----------")

    # Обчислення Monte-Carlo
    num_experiments = [1000,100000]
    for num_experiment in num_experiments:
        result = monte_carlo_integral(f, a, b, num_experiment)
        error = abs(result - result_integral)
        print(
           f"| {num_experiment:<10} "
           f"| {result:>12f}"
           f"| {error:.6f}|"
         )

    # Створення діапазону значень для x
    x = np.linspace(-0.5, 2.5, 400)
    y = f(x)
    # Створення графіка
    fig, ax = plt.subplots()
    # Малювання функції
    ax.plot(x, y, 'r', linewidth=2)
    # Заповнення області під кривою
    ix = np.linspace(a, b)
    iy = f(ix)
    ax.fill_between(ix, iy, color='gray', alpha=0.3)
    # Налаштування графіка
    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, max(y) + 0.1])
    ax.set_xlabel('x')
    ax.set_ylabel('f(x)')
    # Додавання меж інтегрування та назви графіка
    ax.axvline(x=a, color='gray', linestyle='--')
    ax.axvline(x=b, color='gray', linestyle='--')
    ax.set_title('Графік інтегрування f(x) = x^2 від ' + str(a) + ' до ' + str(b))
    plt.grid()
    plt.show()

