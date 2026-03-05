def safe_reports(data: list[list[int]]) -> int:
    safe = 0
    for row in data:
        direction = None 
        ok = True
        for i in range(len(row) - 1):
            diff = row[i + 1] - row[i]
            if diff == 0:
                ok = False
                break
            if direction is None:
                direction = diff > 0
            else:
                if (diff > 0) != direction:
                    ok = False
                    break
            if abs(diff) < 1 or abs(diff) > 3:
                ok = False
                break
        if ok:
            safe += 1
    return safe

# Convert the data into 2d array [[]]
data = []
with open("data.txt", "r") as f:
    for line in f:
        row = [int(x) for x in line.split()]
        data.append(row)

testing = [
    [7, 6, 4, 2, 1],
    [1, 2, 7, 8, 9],
    [9, 7, 6, 2, 1],
    [1, 3, 2, 4, 5],
    [8, 6, 4, 4, 1],
    [1, 3, 6, 7, 9]
]

print(safe_reports(testing)) # Gives 2
print(safe_reports(data)) # Gives 432