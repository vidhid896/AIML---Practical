b = [" "] * 9

def show():
    for i in range(0, 9, 3):
        print(b[i:i+3])

for turn in range(9):
    show()
    p = "X" if turn % 2 == 0 else "O"
    n = int(input(f"Player {p}, enter position (1-9): ")) - 1

    if n < 0 or n > 8 or b[n] != " ":
        print("Invalid move")
        continue

    b[n] = p

    if any(all(b[i+j] == p for j in range(3)) for i in (0, 3, 6)) or any(all(b[i+j] == p for i in (0, 3, 6)) for j in range(3)) or all(b[i] == p for i in (0, 4, 8)) or all(b[i] == p for i in (2, 4, 6)):
        show()
        print(p, "Wins!")
        break
else:
    show()
    print("Draw")
