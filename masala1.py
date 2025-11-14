def func1(numbers):
    for i in numbers[:]: 
        if i == 0:
            numbers.remove(i)
            numbers.append(0)
    return numbers


numbers =  [3,0,4,0,0,0,6,2,0,6,7,6,0,0,0,9,10,7,4,4,5,3,0,0,2,9,7,1]
print(func1(numbers)) 
