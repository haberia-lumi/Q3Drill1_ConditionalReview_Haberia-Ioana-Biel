from pyscript import display, document

#String Variables. This will be displayed if the student passes or fails
passed = "Congratulations, you passed!"
failed = "Try again next quarter, you failed :("

#This is to get the inputed grade value
def adding_numbers(e):  
  grade1 = float(document.getElementById("score1").value)
  grade2 = float(document.getElementById("score2").value)
  
  #Setting limit for inputed value for grades
  if grade1 > 100 or grade2 > 100:
    document.getElementById("result").innerText = "❌ Error: Grades must not be greater than 100"

  #Formula if grade values are acceptable 
  else:
    added = grade1 + grade2
    average = added / 2
    # Rounds the computed value to two decimal places
    final = round(average, 2)

    #Displays pass or fail
    passfail = passed if average >=75 else failed

    #Displays computed average and if the student passed or failed
    document.getElementById("result").innerText = f"Average: {final}\n Status: {passfail}"


