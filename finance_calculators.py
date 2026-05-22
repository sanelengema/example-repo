import math
# PSEUDOCODE:
# Display the menu to the user showing the two calculator options
# Ask the user to type "investment" or "bond"
# Convert the input to lowercase so capitalisation doesn't matter
# If the user selects "investment":
# Ask for deposit amount, interest rate, number of years, and interest type
# If interest type is "simple":  calculate A = P * (1 + r * t)
# If interest type is "compound": calculate A = P * math.pow((1 + r), t)
# Print the total amount
# If the user selects "bond":
# Ask for present house value, annual interest rate, and number of months
# Calculate monthly interest rate: i = (annual_rate / 100) / 12
# Calculate monthly repayment: repayment = (i * P) / (1 - (1 + i) ** (-n))
# Print the monthly repayment amount
# If the user enters anythbing else, display an error message

# Display menu and get user's choice
print("Investment: to calculate the amount of interest you'll earn on "
      "your investment.")
print()
print("Bond: to calculate the amount you'll have to pay on a home loan.")
print()
choice = input("Enter either 'investment' or 'bond' from the menu above "
               "to proceed: ")

# Convert to lowercase so any capitalisation works
choice = choice.lower()
print()

# Investment calculator
if choice == "investment":
    # Get inputs from the user
    P = float(input("Enter the amount of money you are depositing: "))
    rate = float(input("Enter the interest rate as a percentage "
                       "(e.g. 8 for 8%): "))
    t = float(input("Enter the number of years you plan to invest: "))
    interest = input("Do you want 'simple' or 'compound' interest? ").lower()

    # Convert percentage to decimal
    r = rate / 100

    # Calculate based on interest type chosen
    if interest == "simple":
        A = P * (1 + r * t)
        print(f"With simple interest, after {int(t)} years "
              f"you will have: R{round(A, 2)}")

    elif interest == "compound":
        A = P * math.pow((1 + r), t)
        print(f"With compound interest, after {int(t)} years "
              f"you will have: R{round(A, 2)}")

    else:
        print("Invalid interest type. Please enter either"
              " 'simple' or 'compound'.")

# Bond repayment calculator
elif choice == "bond":
    # Get inputs from the user
    P = float(input("Enter the present value of the house (e.g. 100000): "))
    annual_rate = float(input("Enter the annual interest rate as a "
                              "percentage (e.g. 7 for 7%): "))
    n = int(input("Enter the number of months to repay the bond (e.g. 120): "))

    # Calculate monthly interest rate
    i = (annual_rate / 100) / 12

    # Calculate and print monthly repayment
    repayment = (i * P) / (1 - (1 + i) ** (-n))
    print(f"Your monthly bond repayment will be: R{round(repayment, 2)}")

# Handle invalid menu choice
else:
    print("Invalid selection. Please run the program again and enter"
          " either 'investment' or 'bond'.")
