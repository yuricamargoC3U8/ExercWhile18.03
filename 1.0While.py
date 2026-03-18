import math

counter = 0
sum = 0
print('Type [-1] to exit repetition')
while True:
    number = int(input('Enter a number: '))
    if number == -1:
        break
    counter += 1
    sum += number
print('Quantity of numbers typed: ', counter)
print('The sum of {} numbers you typed is {}'.format(counter, sum))