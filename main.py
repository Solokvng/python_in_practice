R, C = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(R)]

# TODO: result = the transposed grid (C rows of R numbers), negatives replaced by 0
#   hint: outer loop over columns, inner loop over rows, if/else in front
result = [[grid[r][c] if grid[r][c] > 0 else 0 for r in range(R)] for c in range(C)]
# TODO: positive = True only when every ORIGINAL cell is greater than 0
positive = all(x > 0 for row in grid for x in row)

for row in result:
    print(*row)
print("all_positive:", "yes" if positive else "no")
