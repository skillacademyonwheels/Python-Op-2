height = float(input("Enter your height in meters: "))
weight = float(input("Enter your weight in kilograms: "))
bmi = weight / height ** 2
print("Your BMI is ",bmi)

if bmi < 18.5:
    print("You are underweight")
elif 18.5 <= bmi < 24.9:
    print("You have a normal weight")
elif 25 <= bmi < 29.9:
    print("You are overweight")
elif 30 <= bmi < 34.9:
    print("You have Obesity class I")
elif 35 <= bmi < 39.9:
    print("You have Obesity class II")
else:
    print("You have Obesity class III")
