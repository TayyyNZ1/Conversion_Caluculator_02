# Date: 10 June 2026
# Author: Talia Poole
# Assisted by video on Teams (conversion hints)

distance_dict = {
    "mm": 1000,
    "cm": 100,
    "m": 1,
    "km": 0.1
}

# Intro/instructions    
intro = print("\nWelcome to the conversion calculator! We convert your entered values into your chosen units. When using the calculator, please only use abbreviated terms, e.g. 'cm' instead of 'centimeters'. Now, let's begin...")
        
# Ask for value and units, assuming they are valid
num = float(input("\nWhat number are you converting? "))
orig_unit = input("What unit is it currently in? ")
new_unit = input("What unit would you like it converted to? ")

# Error checking
def num_check(num):
    error = "Please enter a real number that is more than zero\n"
    while True:
        try: 
            # Ask the user for a number
            response = float(input(num))

            # See if num is valid
            if response > 0:
                return response
            else:
                print(error)
        except ValueError:
            print(error)

        
# Main program

keep_going = ""
while keep_going == "":
        
    num = float(input("\nWhat number are you converting? "))
    orig_unit = input("What unit is it currently in? ")
    new_unit = input("What unit would you like it converted to? ")

    # Getting the new units (multiplying to decrease distance, e.g. m to cm)
    multiply_by = distance_dict[new_unit]
    standard = num * multiply_by

    # Getting the new units (dividing to increase distance, e.g. m to km)
    divide_by = distance_dict[orig_unit]
    answer = standard / divide_by

    # Telling user the conversion
    print(f"{num}{orig_unit} is {answer}{new_unit} ")
    keep_going = input(f"\nTo use again, press enter. To finish program, hit any other key.")

print("Thank you for using the conversion calculator! Have a nice day:) \n")
