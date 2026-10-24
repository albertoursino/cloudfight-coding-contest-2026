from pathlib import Path

import tqdm


def create_board(radii: int) -> list[list[str]]:
    board = []

    n = 4 * radii + 1
    h = 2 * radii + 1

    for i in range(h):
        row = ["-" for _ in range(n)]
        board.append(row)

    for i in range(radii, n - radii, 2):
        board[0][i] = "*"

    board[-1] = board[0].copy()

    for k in range(1, h - 1):
        g = abs(radii - k)

        board[k][g] = "*"
        board[k][n - g - 1] = "*"

        for j in range(g + 2, n - g - 1, 2):
            board[k][j] = "O"

    # board[radii][0] = "1"
    # board[0][radii] = "2"
    # board[0][3 * radii] = "3"
    # board[radii][4 * radii] = "4"
    # board[2 * radii][3 * radii] = "5"
    # board[2 * radii][radii] = "6"

    return board


def create_border(n: int) -> list[list[int, int]]:
    border = []

    for i in range(n):
        border.append((n - i, i))
    for i in range(n):
        border.append((0, n + 2 * i))
    for i in range(n):
        border.append((i, 3 * n + i))
    for i in range(n):
        border.append((n + i, 4 * n - i))
    for i in range(n):
        border.append((2 * n, 3 * n - 2 * i))
    for i in range(n):
        border.append((2 * n - i, n - i))

    return border


def find_new_pos(coordinates: list[int, int], borders: list[list[int, int]], direction: str) -> int:
    for e in borders:
        if coordinates == e:
            if direction == "F":
                return borders[(borders.index(e) + 1) % len(borders)]
            if direction == "B":
                return borders[(borders.index(e) - 1) % len(borders)]


def shoot(board: list[list[str]], numbers: list[list[int, int]], h: int, n: int) -> list[list[str]]:
    count_board = [[0 for _ in range(n)] for _ in range(h)]

    for number, row_index, column_index in numbers:
        if number in [1, 4]:
            # print("Number is 1 or 4, modifying row:", row_index)
            count_board[row_index] = [count_board[row_index][c] + 1 for c in range(n)]

        if number == 2:
            # print("Number is 2, modifying diagonal from top-left to bottom-right starting at:", row_index, column_index)
            for i in range(1, h):
                if row_index + i >= h or column_index + i >= n:
                    break
                count_board[row_index + i][column_index + i] += 1

        if number == 3:
            # print("Number is 3, modifying diagonal from top-right to bottom-left starting at:", row_index, column_index)
            for i in range(1, h):
                if row_index + i >= h or column_index - i < 0:
                    break
                count_board[row_index + i][column_index - i] += 1

        if number == 5:
            # print("Number is 5, modifying diagonal from bottom-right to top-left starting at:", row_index, column_index)
            for i in range(1, h):
                if row_index - i < 0 or column_index - i < 0:
                    break
                count_board[row_index - i][column_index - i] += 1

        if number == 6:
            # print("Number is 6, modifying diagonal from bottom-left to top-right starting at:", row_index, column_index)
            for i in range(1, h):
                if row_index - i < 0 or column_index + i >= n:
                    break
                count_board[row_index - i][column_index + i] += 1

    for i in range(h):
        for j in range(n):
            if count_board[i][j] == 2 and board[i][j] == "O":
                board[i][j] = "M"
            elif count_board[i][j] > 2 and board[i][j] == "M":
                board[i][j] = "O"

    return board.copy()


def solve(
    board: list[list[str]],
    radius: int,
    instructions: list[list[str]],
    coordinates: list[list[int, int]],
    borders: list[list[int, int]],
) -> list[list[str]]:
    active = [False for _ in coordinates]
    actual_board = board.copy()

    for instruction in instructions:
        for i, e in enumerate(instruction):
            if e in ["F", "B"]:
                coordinates[i] = find_new_pos(coordinates[i], borders, e)
            elif e == "T":
                active[i] = not active[i]

        numbers = []
        for i, coord in enumerate(coordinates):
            if active[i]:
                numbers.append((i + 1, coord[0], coord[1]))

        actual_board = shoot(actual_board, numbers, 2 * radius + 1, 4 * radius + 1)

    return actual_board


input_file = "solutions/prob1/level-4/" + "in_level-4_2-large.txt"
output_file = input_file + ".out"

data = Path(input_file).read_text()
Path(output_file).write_text("")

instructions = []
count = 0
for i, line in tqdm.tqdm(enumerate(data.splitlines())):
    if i == 0:
        num_boards = int(line)
        # print("Number of boards:", num_boards)
        continue

    if count == 0:
        # print("Reading radius:", line)
        radius = int(line)
        count += 1
        continue

    if count == 1:
        # print("Reading number of instructions:", line)
        num_instructions = int(line)
        count += 1
        continue

    if not line.strip():
        count = 0
        # print("Instructions: ", instructions)
        board = create_board(radius)
        # print("Board created:", board)
        coordinates = [
            (radius, 0),
            (0, radius),
            (0, 3 * radius),
            (radius, 4 * radius),
            (2 * radius, 3 * radius),
            (2 * radius, radius),
        ]

        borders = create_border(radius)

        result = solve(board, radius, instructions, coordinates, borders)

        with open(output_file, "a") as f:
            f.writelines("".join(row) + "\n" for row in result)
            f.write("\n")

    if count > 1:
        # print("Reading instruction line:", line)
        line = line.replace(" ", "")
        instructions.append(list(line))
        continue
