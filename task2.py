import turtle


def koch_line(t, length, level):
    """Малює одну лінію Коха з рекурсією."""
    if level == 0:
        t.forward(length)
    else:
        length /= 3
        koch_line(t, length, level - 1)
        t.left(60)
        koch_line(t, length, level - 1)
        t.right(120)
        koch_line(t, length, level - 1)
        t.left(60)
        koch_line(t, length, level - 1)


def koch_snowflake(level):
    screen = turtle.Screen()
    screen.title(f"Сніжинка Коха — рівень {level}")

    t = turtle.Turtle()
    t.speed(0)
    t.penup()
    t.goto(-150, 100)  # стартова позиція, щоб фрактал помістився
    t.pendown()

    # Малюємо три сторони трикутника
    for _ in range(3):
        koch_line(t, 300, level)
        t.right(120)

    turtle.done()


def main():
    level = int(input("Введіть рівень рекурсії (0–6): "))
    if level < 0:
        level = 0
    if level > 6:
        level = 6
    koch_snowflake(level)


if __name__ == "__main__":
    main()
