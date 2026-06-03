# 153, 1+125+27=153
# 27,  4+49=53
number=int(input("Enter a 3 digit number: "))
result=0
i=number
while i>0:
    digit=i%10
    result=result+(digit**3)
    i=i//10
if result== number:
    print(f"{number} is an armstrong number")
else:
    print(f"{number} isn't an armstrong number")