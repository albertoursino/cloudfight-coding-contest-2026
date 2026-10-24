from pathlib import Path


def find_numbers(board: list[list[str]]) -> list[tuple[int, int, int]]:
    """Return the number and its coordinates, or None if no number is present."""
    numbers = []
    for row_index, row in enumerate(board):
        for column_index, cell in enumerate(row):
            if cell.isdigit():
                numbers.append((int(cell), row_index, column_index))
    return numbers


def solve(board: list[list[str]], h: int, n: int) -> list[list[str]]:
    numbers = find_numbers(board)
    print("Found numbers:", numbers)

    count_board = [[0 for _ in range(n)] for _ in range(h)]

    for number, row_index, column_index in numbers:
        if number in [1, 4]:
            print("Number is 1 or 4, modifying row:", row_index)
            count_board[row_index] = [count_board[row_index][c] + 1 for c in range(n)]

        if number == 2:
            print("Number is 2, modifying diagonal from top-left to bottom-right starting at:", row_index, column_index)
            for i in range(1, h):
                if row_index + i >= h or column_index + i >= n:
                    break
                count_board[row_index + i][column_index + i] += 1

        if number == 3:
            print("Number is 3, modifying diagonal from top-right to bottom-left starting at:", row_index, column_index)
            for i in range(1, h):
                if row_index + i >= h or column_index - i < 0:
                    break
                count_board[row_index + i][column_index - i] += 1

        if number == 5:
            print("Number is 5, modifying diagonal from bottom-right to top-left starting at:", row_index, column_index)
            for i in range(1, h):
                if row_index - i < 0 or column_index - i < 0:
                    break
                count_board[row_index - i][column_index - i] += 1

        if number == 6:
            print("Number is 6, modifying diagonal from bottom-left to top-right starting at:", row_index, column_index)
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

    return board


input_file = "solutions/prob1/level-3/" + "in_level-3_2-large.txt"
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
        # print("Reading board metadata line:", line)
        data = line.split(" ")
        h = int(data[1])
        n = int(data[2])
        continue

    if "-" in line:
        # print("Reading board line:", line)
        board.append(list(line))
        continue

    if not line.strip():
        # print("End of board detected. Starting to solve with height:", h, "width:", n)
        result = solve(board, h, n)

        with open(output_file, "a") as f:
            f.writelines("".join(row) + "\n" for row in result)
            f.write("\n")

        board = []
        h = None
        n = None
        print("\n")
        continue
