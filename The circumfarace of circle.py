import math

# Formula is pie 2R

r = float(input('What is thr radius of circle? :'))

value_of_pi = math.pi

circum = value_of_pi*2*r

circum = round(circum, 2)


print(f'The circumfarace of circle is {circum}')