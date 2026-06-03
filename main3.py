firstnum=int(input("Enter a number: "))
lastnum=int(input("Enter a number: "))
sum_of_all=0
i=firstnum
while i<=lastnum:
    sum_of_all=sum_of_all+i
    i=i+1
print(f"The sum of {firstnum} through {lastnum} is {sum_of_all}")