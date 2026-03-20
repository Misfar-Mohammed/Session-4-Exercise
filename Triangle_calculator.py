side1 = float(input("Enter first side: "))
side2 = float(input("Enter second side: "))
side3 = float(input("Enter third side: "))

if side1 == side2 == side3:
    triangle_type = "Equilateral Triangle"
elif side1 == side2 or side2 == side3 or side1 == side3:
    triangle_type = "Isosceles Triangle"
else:
    triangle_type = "Scalene Triangle"

print("\n--- Triangle Type ---")
print("The triangle is:", triangle_type)