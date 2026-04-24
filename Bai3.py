def calculate_bmi(weight, height): 
  try: 
    bmi = weight / (height ** 2)
    return bmi
  except ZeroDivisionError:
    print("Error: Height cannot be zero.")
    return None
  
def classify_bmi(bmi):
  if bmi < 18.5:
    return "Gầy"
  elif 18.5 <= bmi < 25:
    return "Bình thường"
  else:    
    return "Thừa cân"
  
if __name__ == "__main__":
  try:
    weight = float(input("Enter your weight in kg: "))
    height = float(input("Enter your height in meters: "))
    
    bmi = calculate_bmi(weight, height)
    if bmi is not None:
      classification = classify_bmi(bmi)
      print(f"Your BMI is: {bmi:.2f}")
      print(f"You are classified as: {classification}")
  except ValueError:
    print("Error: Please enter valid numbers for weight and height.")