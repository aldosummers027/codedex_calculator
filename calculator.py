# Calculator Project by Aldo
print('''
    ==================
    Area Calculator 📐
    ==================
    1) Triangle
    2) Rectangle
    3) Square
    4) Circle
    5) Quit
      ''')

shape_number = input('Which shape: ')

print(shape_number)

if shape_number == '1':
    print('Triangle')
    base = float(input('Base: '))
    height = float(input('Height: '))
    area = (height * base) / 2
    print(f'The area of the triangle is {area}.')
elif shape_number == '2':
    print('Rectangle')
    length = float(input('Length: '))
    width = float(input('Width: '))
    area = length * width
    print(f'The area of the rectangle is {area}.')
elif shape_number == '3':
    print('Square')
    side = float(input('Side: '))
    area = side * side
    print(f'The area of the square is {area}.')
elif shape_number == '4':
    print('Circle')
    radius = float(input('Radius: '))
    area = 3.14 * (radius * radius)
    print(f'The area of the circle is {area}.')
elif shape_number == '5':
    print('Thanks for using calcullator.py')
else:
    print('Invalid input')
