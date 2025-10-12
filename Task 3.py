classesattended=int(input("Enter the classesattended"))
classesheld=int(input("Enter the classesheld"))
requriedpercentage=75
percentage=(classesattended / classesheld)*100
percentage=("percentage=",percentage)
if classesattended  <= requriedpercentage:
    print("Not the allowed to sit in exam")
else:
    print("allowed to sit in exam")


marks=int(input("Enter a total marks"))
marks=int(input("Enter a Aptitude marks"))
marks=int(input("Enter a Gp marks"))
if marks < 390 and marks < 400:
    print("salary=",30000)
elif 380 > marks <390 and Aptitude >=85:
    print("salary=",28000)
elif 370> marks <=380 and Gp >=90:
    print("salary=",25000)
else:
    print("salary=",Withoutsalary)

year=input("Enter the year(1-2)")
sem=int(input("Enter the semester(1-4)"))
if year==1 and sem==1:
    print("subjects=Tamil,english,maths,science")
elif year==1 and sem==2:
    print("subjects=tamil,english,pp2,cp")
elif year==2 and sem==3:
    print("subjects=tamil,physics,chemistry,maths")
elif year==2 and sem==4:
    print("subjects=biology,zoology,ph2,a12")
else:
    print("subjects are failed")


salary=int(input("Enter a salary"))
year=int(input("Enter a year"))
bonus=salary*0.05
netamount=salary+bonus
if year>5:
    print("You get bonus 5 percentage")
else:
    print("Without Bonus")
    print("Amount=",netamount)


Quantity=int(input("Enter a Quantity Values"))
Cost=100
Totalcost=Quantity*Cost
if Quantity > 1000:
    print("Discount of 20percentage")
else:
    print("Its not Discount")
    print("Total Cost=",Totalcost)

name=input("Enter a name:")
mailid=input("Enter Mail id")
if name==name:
    print("name Verified")
    if mailid==mailid:
       print("Mail id  Verified")
    else:
        print("Mail id incorrect")
else:
    print("name incorrect")

temp=int(input("Enter the temparature"))
if temp<0:
    print("Freezing Weather")
elif temp<0 and temp<10:
    print("Very cold Weather")
elif temp<10 and temp<20:
    print("Cold Weather")
elif temp<20 and temp<30:
    print("Normal in temp")
elif temp<30 and temp<40:
    print("Its Hot")
elif temp>40 and temp>=40:
    print("Very Hot")
else:
    print("Very Very Hot")


length=int(input("Enter a length value"))
breath=int(input("Enter a breath value"))
if length==breath:
    print("its is a square")
else:
    print("its is not square")


a=int(input("Enter a num"))
b=int(input("Enter a num"))
c=int(input("Enter a num"))
if a==b:
    print("Equilateral")
if b==c:
    print("Isosceles")
elif c==b:
    print("Scalene")
else:
    print("Not Equilateral")

a=int(input("Enter a num"))
b=int(input("Enter a num"))
oper=input("Enter a operators(+,_,*,/)")
if oper=='+':
    print("Addition:",a+b)
elif oper=='_':
    print("Sub:",a_b)
elif oper=='*':
    print("Multi:",a*b)
elif oper=='/':
    print("Division:",a/b)
else:
    print("invalid operator")


