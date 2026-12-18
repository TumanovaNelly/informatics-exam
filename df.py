def distance(x, y):
    cnt = 0
    for i in range(len(x)):
        if x[i] != y[i]: cnt += 1
    return cnt

other_codes = ["00001", "01111", "10110"]
potential_codes = [f"1{num:03b}0" for num in range(0, 1 << 3)]

for code in potential_codes:
    flag = True
    for other_code in other_codes:
        if distance(code, other_code) < 3:
            flag = False
            break
    if flag: print(code)