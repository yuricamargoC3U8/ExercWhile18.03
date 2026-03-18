counter = 0
total = 0
print("Type [-1] to exit or when you are done with this program.")
subject = str(input("Type your subject: "))
while True:
    grade = float(input('Enter your grade: '))
    if grade == -1:
        break
    counter += 1
    total += grade        # The += means sum = **sum** + grade. The + is the **sum**
print('The sum of {} grades you typed is {}'.format(counter, total))  # Shows the sum of the grades.
print("The subject you applied to is: ", subject) # Shows what subject you initially applied to.
print('The class of {} students had the average of {}'.format(counter, total/counter))


#   print('Quantity of grades typed: ', counter)  # Shows the quantity of numbers you typed.
#   print(f"The average grade is: {total/counter:.2f}")  # Shows what the average grade of the class is.
