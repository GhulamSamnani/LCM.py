num1 = int(input('Enter First Number: '))
num2 = int(input('Enter Second Number: '))

greater = max(num1,num2)

while True:
    if greater % num1 == 0 and greater % num2 == 0:
        print(f"The value of {num1} and {num2} is:" , greater)
        break
    greater +=1

