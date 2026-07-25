def grade_calculator(user_input):
    try:
        percentage=float(user_input)
        if percentage<0 or percentage> 100:
            print("enter correct marks between 0 to 100")
        elif percentage >= 90:
            print("you got A grade")
        elif percentage>=80:
           print("you got B grade")
        elif percentage>=70:
           print("you got C grade")
        else:
           print("you are fail")
    except ValueError:
      print("please enter valid input")

def user_data():
    while True:
        user_input=input("press enter to continueor write done to exit: ").lower().strip()
        if user_input=="done":
          break
        try:
            max_marks=float(input("enter maximum marks"))
            obt_marks=float(input("enter obtained marks"))    
            if max_marks>0:
                percentage=float((obt_marks/max_marks)*100)
                print()
                grade_calculator(percentage)
            else:
                print("enter valid number")
        except ValueError:
            print("enter valid number")
        
user_data()
        


             

