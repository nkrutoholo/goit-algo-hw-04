import turtle


def koch(t: turtle.Turtle, length: float, level: int):
    if level == 0:
        t.forward(length)
    else:
        koch(t, length / 3, level - 1)
        t.left(60)
        koch(t, length / 3, level - 1)
        t.right(120)
        koch(t, length / 3, level - 1)
        t.left(60)
        koch(t, length / 3, level - 1)


def draw_snowflake(level: int, size: float = 300):
    screen = turtle.Screen()
    screen.title(f"Koch snowflake — recursion level {level}")
    screen.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)
    t.color("#1f6feb")
    t.hideturtle()

    t.penup()
    t.goto(-size / 2, size / 3)
    t.pendown()

    for _ in range(3):
        koch(t, size, level)
        t.right(120)

    screen.mainloop()


def main():
    print("=== Koch snowflake ===")
    try:
        level = int(input("Enter recursion level (0-5 recommended): "))
    except ValueError:
        print("Error: please enter an integer.")
        return

    if level < 0:
        print("Error: recursion level must be 0 or greater.")
        return
    if level > 6:
        print("Warning: level > 6 is very slow. Try 0-5.")
        return

    draw_snowflake(level)


if __name__ == "__main__":
    main()
