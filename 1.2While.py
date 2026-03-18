counter = 0
total = 0
print('Type [0] to exit this program.')
while True:
    number = float(input('Enter a full number: '))
    if number == 0:
        break
    elif number % 2 == 0:
        total += number
        counter += 1
print(f"The average is:  {total/counter:.4f}")
print("The numbers you wrote is: {}".format(counter, total))