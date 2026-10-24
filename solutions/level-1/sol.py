from pathlib import Path


def solve(radii: int) -> list[list[str]]:
    result = []

    n = 4 * radii + 1
    h = 2 * radii + 1

    for i in range(h):
        row = ["-" for _ in range(n)]
        result.append(row)

    for i in range(radii, n - radii, 2):
        result[0][i] = "*"

    result[-1] = result[0]

    for k in range(1, h - 1):
        g = abs(radii - k)

        result[k][g] = "*"
        result[k][n - g - 1] = "*"

        for j in range(g + 2, n - g - 1, 2):
            result[k][j] = "O"

    return result


input_file = "solutions/prob1/level-1/in_level-1_2-large.txt"
output_file = input_file + ".out"

data = Path(input_file).read_text()
Path(output_file).write_text("")

for i, line in enumerate(data.splitlines()):
    if i == 0:
        continue
    print("Radii:", line)
    radii = int(line)
    result = solve(radii)
    with open(output_file, "a") as f:
        f.writelines("".join(row) + "\n" for row in result)
        f.write("\n")

    print("\n\n")
