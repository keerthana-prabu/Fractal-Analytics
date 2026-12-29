#Exercise 4 – Number Analysis
#Concepts: Loops, conditions and logical thinking.

num = int(input("Enter a number: "))
if num <= 1:
    print(num,"is not a prime number")
else:
    is_prime = True
    for i in range(2,num):
        if num%i==0:
            is_prime = False
            break
    if is_prime:
        print(num,"is a prime number")
    else:
        print(num,"is not a prime number")

print("\nMultiplication Table")
for i in range(1,11):
    print(num,"x",i,"=",num*i)