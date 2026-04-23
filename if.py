Year=int(input("Enter Your Year"))

if Year%4==0:
    print (Year,"is the leap year")
elif Year%2==0:
    print (Year,"is the leap year")
elif Year%100==0:
    print(Year,"is the leap year ")
else:
    print(Year,"is not leap year")