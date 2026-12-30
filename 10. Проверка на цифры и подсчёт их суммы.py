s = input()

if s.isdigit():
    total = sum(int(digit) for digit in s)
    print(f"Sum = {total}")
else:
    print("Not only digits")
