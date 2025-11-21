def draw_triangle(height):
    for i in range(height):
        spaces = " " * (height - i - 1)
        if i == height - 1:
            inside = "_" * (2 * i)
        else:
            inside = " " * (2 * i)
        print(spaces + "/" + inside + "\\")

draw_triangle(5)
