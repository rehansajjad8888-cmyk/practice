def user_data():
    height_cm=float(input("enter your height in centimeters: "))
    weight_kg=float(input("enter your weight in kg: "))
    height_m=height_cm/100
    return weight_kg,height_m
def calculate_bmi(weight_kg,height_m):
    bmi=weight_kg/height_m**2
    print(f"your bmi is,{bmi:.2f}")
    return bmi
def calculate_obessty(bmi):
    if bmi>0:
        if bmi<18.5:
            print("you are very under weight")
        elif bmi<25:
            print("you are normal weight")
        elif bmi<30:
            print("you are overweight")
        elif bmi<35:
            print("you are obese")   
        else:
            print("you are obese (class 1 or 2)") 
    else:
        print("enter valid data")
def calculation():
    while True:
         a=input("press enter to start calculator or write exit to exit: ")
         if a=="exit":
            break
         weight_kg,height_m=user_data()  
         bmi=calculate_bmi(weight_kg,height_m)
         calculate_obessty(bmi)
calculation()

