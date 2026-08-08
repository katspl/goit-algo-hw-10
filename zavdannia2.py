import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as spi


# Функція та межі інтегрування
def f(x):
    return x**2


a = 0  # нижня межа
b = 2  # верхня межа

np.random.seed(42)


def monte_carlo_integration(f, a, b, num_points=100_000):
    """Обчислення визначеного інтеграла методом Монте-Карло
    (метод 'hit-or-miss' у прямокутнику, що охоплює область під кривою).
    """
    # Максимальне значення функції на відрізку [a, b] (для побудови
    # прямокутника, що гарантовано містить всю область під кривою)
    x_check = np.linspace(a, b, 10_000)
    y_max = f(x_check).max()
    y_min = 0  # функція невід'ємна на [0, 2]

    # Генеруємо випадкові точки в прямокутнику [a, b] x [y_min, y_max]
    x_rand = np.random.uniform(a, b, num_points)
    y_rand = np.random.uniform(y_min, y_max, num_points)

    # Точки, що потрапили під криву f(x)
    under_curve = y_rand < f(x_rand)

    # Площа прямокутника
    rect_area = (b - a) * (y_max - y_min)

    # Оцінка площі (інтеграла) = частка точок під кривою * площа прямокутника
    integral_estimate = under_curve.sum() / num_points * rect_area

    return integral_estimate, x_rand, y_rand, under_curve, y_max


if __name__ == "__main__":
    # --- Обчислення методом Монте-Карло ---
    num_points = 100_000
    mc_result, x_rand, y_rand, under_curve, y_max = monte_carlo_integration(
        f, a, b, num_points
    )

    # --- Аналітичний розрахунок (для f(x) = x^2: інтеграл = x^3/3) ---
    analytical_result = (b**3 - a**3) / 3

    # --- Обчислення за допомогою quad ---
    quad_result, quad_error = spi.quad(f, a, b)

    print(f"Метод Монте-Карло ({num_points} точок): {mc_result:.6f}")
    print(f"Аналітичний результат:                  {analytical_result:.6f}")
    print(
        f"Результат quad:                          {quad_result:.6f} (похибка: {quad_error:.2e})"
    )
    print()
    print(
        f"Абсолютна похибка (Монте-Карло vs аналітичний): {abs(mc_result - analytical_result):.6f}"
    )
    print(
        f"Відносна похибка (Монте-Карло vs аналітичний): {abs(mc_result - analytical_result) / analytical_result * 100:.3f}%"
    )

    # --- Дослідження збіжності: як похибка залежить від кількості точок ---
    print()
    print("=== Збіжність методу Монте-Карло ===")
    sample_sizes = [100, 1_000, 10_000, 100_000, 1_000_000]
    for n in sample_sizes:
        result, *_ = monte_carlo_integration(f, a, b, n)
        error = abs(result - analytical_result)
        print(f"N={n:>8} | результат={result:.6f} | похибка={error:.6f}")

    # --- Побудова графіка ---
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    # Лівий графік: класична візуалізація функції та області інтегрування
    ax = axes[0]
    x = np.linspace(-0.5, 2.5, 400)
    y = f(x)
    ax.plot(x, y, "r", linewidth=2, label="f(x) = x^2")
    ix = np.linspace(a, b)
    iy = f(ix)
    ax.fill_between(ix, iy, color="gray", alpha=0.3, label="Область інтегрування")
    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, max(y) + 0.1])
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.axvline(x=a, color="gray", linestyle="--")
    ax.axvline(x=b, color="gray", linestyle="--")
    ax.set_title(f"Графік інтегрування f(x) = x^2 від {a} до {b}")
    ax.legend()
    ax.grid(True)

    # Правий графік: точки Монте-Карло (влучили/не влучили під криву)
    ax2 = axes[1]
    plot_n = 3000  # для наочності показуємо лише частину точок
    ax2.scatter(
        x_rand[:plot_n][under_curve[:plot_n]],
        y_rand[:plot_n][under_curve[:plot_n]],
        color="green",
        s=3,
        alpha=0.5,
        label="Під кривою",
    )
    ax2.scatter(
        x_rand[:plot_n][~under_curve[:plot_n]],
        y_rand[:plot_n][~under_curve[:plot_n]],
        color="red",
        s=3,
        alpha=0.5,
        label="Над кривою",
    )
    x_curve = np.linspace(a, b, 200)
    ax2.plot(x_curve, f(x_curve), "k", linewidth=2)
    ax2.set_xlim([a, b])
    ax2.set_ylim([0, y_max])
    ax2.set_xlabel("x")
    ax2.set_ylabel("f(x)")
    ax2.set_title(
        f"Метод Монте-Карло: {plot_n} випадкових точок\nОцінка інтеграла: {mc_result:.4f}"
    )
    ax2.legend()
    ax2.grid(True)

    plt.tight_layout()
    plt.savefig("/mnt/user-data/outputs/monte_carlo_integration.png", dpi=150)
    print("\nГрафік збережено у monte_carlo_integration.png")
