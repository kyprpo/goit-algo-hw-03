def move_disks(n, source, target, auxiliary, state):
    """Рекурсивний алгоритм переміщення дисків."""
    if n == 1:
        disk = state[source].pop()
        state[target].append(disk)
        print(f"Перемістити диск з {source} на {target}: {disk}")
        print(f"Проміжний стан: {state}")
        return

    # Крок 1: перемістити n-1 дисків на допоміжний стрижень
    move_disks(n - 1, source, auxiliary, target, state)

    # Крок 2: перемістити найбільший диск
    move_disks(1, source, target, auxiliary, state)

    # Крок 3: перемістити n-1 дисків на стрижень призначення
    move_disks(n - 1, auxiliary, target, source, state)


def main():
    n = int(input("Введіть кількість дисків: "))

    # Початковий стан
    state = {
        'A': list(range(n, 0, -1)),  # Найбільший диск — перший
        'B': [],
        'C': []
    }

    print(f"Початковий стан: {state}")
    move_disks(n, 'A', 'C', 'B', state)
    print(f"Кінцевий стан: {state}")


if __name__ == "__main__":
    main()
