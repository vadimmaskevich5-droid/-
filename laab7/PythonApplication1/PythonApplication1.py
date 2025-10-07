x1 = int(input("Введите число x "))
y1 = int(input("Введите число y "))
x2 = int(input("Введите число x1 "))
y2 = int(input("Введите число x2 "))
color1 = (x1 + y1) % 2
color2 = (x2 + y2) % 2
same_color = color1 == color2
print("YES" if same_color else "NO")
if same_color:
     print("White" if color1 == 0 else "Black")
