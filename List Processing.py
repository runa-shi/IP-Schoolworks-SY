numbers = []


i=0

while i < 5:
    num_value = int(input(f'Input a number {i + 1}:'))
    numbers.append(num_value)
    i += 1

#sorting

numbers.sort(reverse=True)
print(numbers)

