while True:   # infinite loop
    number = int(input("Enter a number (-1 to stop): "))
    
    if number == -1:   # check for exit condition
        print("Program ended.")
        break          # exit the loop
    
    if number == 0:    # reject 0 as invalid
        print("0 is not a valid input. Please try again.")
        continue       # skip to the next loop iteration
    
    # otherwise, accept and print the number
    print(f"You entered: {number}")

def number_input_loop():
    valid_numbers = []  # list to store valid numbers
    
    while True:
        user_input = input("Enter a number (-1 to stop): ")
        
        # Try to convert input to integer
        try:
            number = int(user_input)
        except ValueError:
            print("That is not a valid number. Please try again.")
            continue
        
        # Stop condition
        if number == -1:
            print("Program ended.")
            break
        
        # Reject 0 as invalid
        if number == 0:
            print("0 is not a valid input. Please try again.")
            continue
        
        # Otherwise, store the valid number
        valid_numbers.append(number)
        print(f"You entered: {number}")
    
    # Calculate and print the average if there are valid numbers
    if valid_numbers:
        average = sum(valid_numbers) / len(valid_numbers)
        print(f"\nThe average of the valid numbers entered is: {average:.2f}")
    else:
        print("\nNo valid numbers were entered, so the average cannot be calculated.")

# Run the program
number_input_loop()
Enter a number (-1 to stop): 5
You entered: 5
Enter a number (-1 to stop): 0
0 is not a valid input. Please try again.
Enter a number (-1 to stop): 10
You entered: 10
Enter a number (-1 to stop): -1
Program ended.

The average of the valid numbers entered is: 7.50
def number_input_loop():
    valid_numbers = []  # list to store valid numbers
    
    while True:  # continuous prompting
        user_input = input("Enter a number (-1 to stop): ")
        
        # Try to convert input to integer
        try:
            number = int(user_input)
        except ValueError:
            print("That is not a valid number. Please try again.")
            continue
        
        # Stop condition
        if number == -1:
            print("Program ended.")
            break
        
        # Reject 0 as invalid
        if number == 0:
            print("0 is not a valid input. Please try again.")
            continue
        
        # Otherwise, store the valid number
        valid_numbers.append(number)
        print(f"You entered: {number}")
    
    # Calculate and print the average if there are valid numbers
    if valid_numbers:
        average = sum(valid_numbers) / len(valid_numbers)
        print(f"\nValid numbers entered: {valid_numbers}")
        print(f"The average of the valid numbers is: {average:.2f}")
    else:
        print("\nNo valid numbers were entered, so the average cannot be calculated.")

# Run the program
number_input_loop()
Enter a number (-1 to stop): 5
You entered: 5
Enter a number (-1 to stop): 0
0 is not a valid input. Please try again.
Enter a number (-1 to stop): 10
You entered: 10
Enter a number (-1 to stop): -1
Program ended.

Valid numbers entered: [5, 10]
The average of the valid numbers is: 7.50
