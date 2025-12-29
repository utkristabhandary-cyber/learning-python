n = 9

# Upper heart arcs
for i in range(n // 2, n + 1, 2):
    left_spaces  = " " * ((n - i) // 2)
    stars        = "*" * i
    middle_space = " " * (n - i)
    print(left_spaces + stars + middle_space + stars)

# Lower inverted triangle
for i in range(n, 0, -1):
    left_spaces = " " * (n - i)
    stars       = "*" * (2 * i - 1)
    print(left_spaces + stars)
