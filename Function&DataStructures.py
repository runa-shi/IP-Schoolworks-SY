def calculate_area(width, length):

    return width * length

length = int(input("Give me the length of the rectangle: "))
width = int(input("Nice! Next, give me the width of the rectangle: "))

area = calculate_area(width, length)

print("The area of the rectangle is: ", area)

