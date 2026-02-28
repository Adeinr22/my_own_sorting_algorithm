from random import randint

amount_of_data = int(input("enter number of elements: "))
numbers = []
for i in range(amount_of_data):
    numbers.append(randint(1,1000))
print("previous list: ")
print(numbers)
current = numbers[:]

while True:
    new_list = []
    for i, val in enumerate(current):
        if i == 0:
            new_list.append(val)
            last_val = val
            last_index = 0
        else:
            if val > last_val:
                new_list.insert(last_index + 1, val)
                last_index += 1
            else:
                new_list.insert(last_index, val)
        last_val = val
        print(new_list)    

    if new_list == sorted(new_list):
        break
    current = new_list    

print("Final sorted list:")
print(new_list)