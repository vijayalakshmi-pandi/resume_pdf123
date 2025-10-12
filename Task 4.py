for i in range(1,10):
    print(i)

sum=0
for i in range(0,11):
    sum+=i
    print(sum)


n=int(input("Enter a number"))
sum=0
for i in range(n+1):
    sum=sum+i
    print(sum)


sum=0
for i in range(10):
    sum+=i
    average =sum/10
print("total number of sum:",sum)
print("total number of average:",average)


for i in range(1,10):
    cube=i**3
    print(cube)


num=int(input("Enter a number"))
for i in range(1,10):
    print(num,'*',i,'=',num*i)


fact=1
num=int(input("Enter a number"))
for i in range(1,10):
    fact+=i
    print(fact)

n=int(input("Enter a number"))
print("Harmonic series")
sum=0
for i in range(1,n+1):
    print(f"1/{i}"," ")
    sum+=1/i
print("sum :",sum)
    


count =0
even=0
odd=0
for i in range(100):
    if(i%2==0):
        even+=1
    else:
        odd+=1
        count+=1
print("number of even:",even)
print("number of odd:",odd)     



sum=0
for i in range(100,201):
    if (i%9==0):
        sum+=i
print("sum:",sum)

for i in range(1,51):
    if (i%3==0)and (i%5==0):
        print("FizzBuzz")
    elif(i%3==0):
        print("Buzz")
    elif(i%5==0):
        print("Fizz")
    else:
        print(i)
        

for i in range(1,100):
    if (i%7==0) and (i%5==0):
        print(i)
        

