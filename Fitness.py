# This is my first project before that i have made hundreds of small and simple projects related Python Essential 1 
# like (Even , Odd Counter, simple calculator , counter , prime number, table etc)
# but this is different than others and my real working start from here . 

print("---- Professional Fitness Calculator : ----")
while True :
    print("\n  -- New User -- ")
    name=str(input("Enter you Name : "))
    weight=float(input("Enter you weight : "))
    height_f=float(input("Enter you height : "))

    # to convert height feet into heigth meters 
    height_m=height_f*0.3048
    # this is a formula 
    # BMI means (Body Mass Index)
    bmi=weight/(height_m**2)
    print("User Name : ---",name)
    print("Calculated BMI : ", round(bmi,2))
    if bmi<18.5:
        category="underweight : "  
    elif 18.5<= bmi <24.9:
        category="Normal weight : "
    elif 25 <= bmi < 29.5:
        category="Overweight : "
    else:
        category="Obesity : "
    # it will show that at which status are you living currently 
    print("Fitness status : ", category)
    repeat=input("If you want to check for another : enter (yes/no)").lower()
    if repeat != "yes":
        print("Thanks. you can leave now : --- ")
        break  
# i am very excited that i have been able to design a code of programming language 
# and my first project has been generated successfully 