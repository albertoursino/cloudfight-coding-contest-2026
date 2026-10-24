from pathlib import Path


def find_number(board: list[list[str]]) -> tuple[int, int, int] | None:
    """Return the number and its coordinates, or None if no number is present."""
    for row_index, row in enumerate(board):
        for column_index, cell in enumerate(row):
            if cell.isdigit():
                return int(cell), row_index, column_index


def solve(board: list[list[str]], radius: int, h: int, n: int) -> list[list[str]]:
    number, row_index, column_index = find_number(board)

    if number in [1, 4]:
        print("Number is 1 or 4, modifying row:", row_index)
        temp = board[row_index].copy()
        temp = "".join(temp)
        temp = temp.replace("O", "M")
        board[row_index] = list(temp)

    if number == 2:
        print("Number is 2, modifying diagonal from top-left to bottom-right starting at:", row_index, column_index)
        for i in range(1, h):
            if board[row_index + i][column_index + i] == "O":
                board[row_index + i][column_index + i] = "M"
            else:
                break

    if number == 3:
        print("Number is 3, modifying diagonal from top-right to bottom-left starting at:", row_index, column_index)
        for i in range(1, h):
            if board[row_index + i][column_index - i] == "O":
                board[row_index + i][column_index - i] = "M"
            else:
                break

    if number == 5:
        print("Number is 5, modifying diagonal from bottom-right to top-left starting at:", row_index, column_index)
        for i in range(1, h):
            if board[row_index - i][column_index - i] == "O":
                board[row_index - i][column_index - i] = "M"
            else:
                break

    if number == 6:
        print("Number is 6, modifying diagonal from bottom-left to top-right starting at:", row_index, column_index)
        for i in range(1, h):
            if board[row_index - i][column_index + i] == "O":
                board[row_index - i][column_index + i] = "M"
            else:
                break

    return board


input_file = "solutions/prob1/level-2/" + "in_level-2_2-large.txt"
output_file = input_file + ".out"

data = Path(input_file).read_text()
Path(output_file).write_text("")

board = []
for i, line in enumerate(data.splitlines()):
    if i == 0:
        num_boards = int(line)
        # print("Number of boards:", num_boards)
        continue

    if "-" not in line and line.strip():
        print("Reading board metadata line:", line)
        data = line.split(" ")
        radius = int(data[0])
        h = int(data[1])
        n = int(data[2])
        # print("Radius:", radius)
        # print("Height:", h)
        # print("Width:", n)
        continue

    if "-" in line:
        print("Reading board line:", line)
        board.append(list(line))
        continue

    if not line.strip():
        print("End of board detected. Starting to solve with radius:", radius, "height:", h, "width:", n)
        result = solve(board, radius, h, n)

        with open(output_file, "a") as f:
            f.writelines("".join(row) + "\n" for row in result)
            f.write("\n")

        board = []
        radius = None
        h = None
        n = None
        print("\n")
        continue
