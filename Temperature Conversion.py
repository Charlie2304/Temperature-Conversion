# [Temperature Conversion]
# [Charlie Smith]
# [05/03/26]
# AS Computer Science

#imports

import time

#Subprograms

def menu():
    global option
    option = 0
    print("What temperature conversion would you like to do?")
    print("1 - Celcius to fahrenheit")
    print("2 - Fahrenheit to celcius")
    option = int(input("Option:  "))

    return(option)

def CtoF():
    celValue = float(input("Enter the value you would like to convert to fahrenheit:  "))
    farValue = (celValue * 1.8) + 32
    farValue = round(farValue, 2)
    print(celValue, "converted into fahrenheit is", farValue, "degrees.")

def FtoC():
    farValue2 = float(input("Enter the value you would like to convert to fahrenheit:  "))
    celValue2 = (farValue2 - 32) / 1.8
    celValue2 = round(celValue2, 2)
    print(farValue2, "converted into celcius is", celValue2, "degrees.")

#Main program

menu()
if (option == 1):
    CtoF()

elif (option == 2):
    FtoC()

else:
    print("Invalid answer, reload the program to try again.")
    time.sleep(2)
    quit()
