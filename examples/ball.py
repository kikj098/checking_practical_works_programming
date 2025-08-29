from math import pi


R = float(input('Введите радиус шара: '))

V = 4 * pi * R**3 / 3
S_ball = 4 * pi * R**2
S_round = pi * R**2

print(f'Объём шара {V:.3f}, а площадь его поверхности {S_ball:.3f}.')
print(f'Площадь проекции шара на плоскость {S_round:.2f}.')