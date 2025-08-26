"""
Author's Solution 1 builds Pascal’s Triangle row-by-row using nested loops. The alignment is added using string multiplication.

Author's Solution 2 adds file export functionality to save the triangle into a .txt file — useful if you want to reuse or print the triangle.

Comparison:

Solution 1 is clean, basic, and easy to follow.
Solution 2 builds on top by applying file I/O — a real-world bonus.
"""
# Solution 1
# rows = int(input("Enter number of rows: "))
# triangle = []
# for i in range(rows):
#     row = [1] * (i + 1)
#     #print(f"This is row print {row}")
#     for j in range(1, i):
#         row[j] = triangle[i-1][j-1] + triangle[i-1][j]
#         #print(f"This is rowj print {row[j]}")
#     triangle.append(row)
#
# for row in triangle:
#     print(' ' * (rows - len(row)), end='')
#     print(' '.join(str(num) for num in row))
#

# Solution 2
rows = int(input("Enter number of rows: "))
triangle = []

for i in range(rows):
    row = [1] * (i + 1)
    for j in range(1, i):
        row[j] = triangle[i-1][j-1] + triangle[i-1][j]
    triangle.append(row)


lines = []
for row in triangle:
    line = ' ' * (rows - len(row)) + ' '.join(str(num) for num in row)
    print(line)
    lines.append(line)

with open("pascals_triangle.txt", "w") as f:
    f.write('\n'.join(lines))
