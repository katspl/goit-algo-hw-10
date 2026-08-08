import time
import sys

COINS = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount: int, coins=COINS) -> dict:
    """Жадібний алгоритм видачі решти.

    На кожному кроці бере найбільший можливий номінал.
    Складність: O(k), де k — кількість номіналів монет (константа,
    не залежить від суми), бо для кожного номіналу виконується
    одна ціла операція ділення.
    """
    result = {}
    remainder = amount
    for coin in coins:
        if remainder <= 0:
            break
        count, remainder = divmod(remainder, coin)
        if count > 0:
            result[coin] = count
    return result


def find_min_coins(amount: int, coins=COINS) -> dict:
    """Алгоритм динамічного програмування для мінімальної кількості монет.

    min_count[s]  — мінімальна кількість монет для суми s
    last_coin[s]  — номінал монети, використаної останньою для суми s

    Складність:
      Час:   O(amount * k), де k — кількість номіналів монет
      Пам'ять: O(amount)
    """
    if amount == 0:
        return {}

    min_count = [0] + [float('inf')] * amount
    last_coin = [0] * (amount + 1)

    for s in range(1, amount + 1):
        for coin in coins:
            if coin <= s and min_count[s - coin] + 1 < min_count[s]:
                min_count[s] = min_count[s - coin] + 1
                last_coin[s] = coin

    result = {}
    s = amount
    while s > 0:
        coin = last_coin[s]
        result[coin] = result.get(coin, 0) + 1
        s -= coin

    # впорядкуємо за спаданням номіналу для зручності виводу
    return dict(sorted(result.items(), key=lambda x: -x[0]))


def total_coins(d: dict) -> int:
    return sum(d.values())


if __name__ == "__main__":
    amount = 113
    print("Сума:", amount)
    print("Жадібний алгоритм:", find_coins_greedy(amount))
    print("Динамічне програмування:", find_min_coins(amount))
    print()

    # Порівняння коректності та кількості монет
    for amt in [1, 6, 11, 41, 99, 113, 999, 12345]:
        g = find_coins_greedy(amt)
        d = find_min_coins(amt)
        print(f"amount={amt:6d} | greedy coins={total_coins(g):3d} {g} "
              f"| dp coins={total_coins(d):3d} {d} "
              f"| same={total_coins(g)==total_coins(d)}")

    print()
    print("=== Порівняння часу виконання ===")
    for amt in [1000, 10000, 100000, 1000000]:
        t0 = time.perf_counter()
        find_coins_greedy(amt)
        t1 = time.perf_counter()
        find_min_coins(amt)
        t2 = time.perf_counter()
        print(f"amount={amt:8d} | greedy: {(t1 - t0)*1000:10.4f} ms | dp: {(t2 - t1)*1000:10.4f} ms")
