import math

# FORMULA = c = sqrt of pow a and pow b

a = float(input('Enter side A :'))
b = float(input('Enter side B :'))

c = math.sqrt(pow(a,2) + pow(b,2))

print(f'The hypothenus of right triangle is {c}')