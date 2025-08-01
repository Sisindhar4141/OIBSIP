#This is BMI index where it used to check the 

def bmi_input():

    name = input("Enter the your name : ")
    weight = int(input(f"{name} could you Please enter your weight :"))
    height = int(input(f"{name} and enter your height in Cm :"))

    BMI = round((weight / ((height / 100) ** 2)),2)

    print(f"\n{name}, your BMI is {BMI:.2f} kg/m².")


    if BMI < 16 :
        print(f"Hey {name} you BMI is {BMI} kg/m.sq and your nedd to conselt a doctor...")
    elif 17 <= BMI <= 18.5:
        print(f"Hey {name} you BMI is {BMI} kg/m.sq and your in a range of 'MILD THINNESS' you need to gane some more weight..")
    elif 18.5 <= BMI <= 24.99:
        print(f"Hey {name} you BMI is {BMI} kg/m.sq and your in a range of 'NORMAL WEIGHT'...")
    elif 25 <= BMI <= 30:
        print(f"Hey {name} you BMI is {BMI} kg/m.sq and your in a range of 'OVER WEIGHT'...")
    else:
        print(f"Hey {name} you BMI is {BMI} kg/m.sq and your in a range of 'OBESE'... you need to lose your weight..." )
    
bmi_input_data = bmi_input()