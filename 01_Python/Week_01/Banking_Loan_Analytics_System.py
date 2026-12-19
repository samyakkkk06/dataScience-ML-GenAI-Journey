from babel.numbers import format_currency

principal_amount = float(input("Enter loan amount: "))
time_for_loan = float(input("Enter loan tenure (years): "))
annual_interest_rate= float(input("Enter annual interest rate (%): "))
monthly_interest_rate = annual_interest_rate/(12*100)
number_of_monthly_payments = time_for_loan * 12

def emi_calculator(principal_amount, monthly_interest_rate, number_of_monthly_payments):
    """Calcualtes the EMI given the principal amount, monthyl interest rate and number of monthly payments"""
    if principal_amount <= 0 or number_of_monthly_payments <= 0 or monthly_interest_rate < 0:
        raise ValueError("Invalid loan details")
    elif monthly_interest_rate == 0:
        monthly_emi = principal_amount / number_of_monthly_payments
    else:
        monthly_emi = (principal_amount * monthly_interest_rate *(1 + monthly_interest_rate)**number_of_monthly_payments) / ((1 + monthly_interest_rate)**number_of_monthly_payments - 1)

    total_repayment = monthly_emi * number_of_monthly_payments
    total_interest = total_repayment - principal_amount
    interest_as_percentage_of_principal = (total_interest / principal_amount) * 100

    return monthly_emi, total_repayment, total_interest, interest_as_percentage_of_principal

monthly_emi, total_repayment, total_interest, interest_as_percentage_of_principal = emi_calculator(principal_amount,monthly_interest_rate,number_of_monthly_payments)


print("=========== LOAN SUMMARY ===========")
print("Loan Amount:".ljust(20), format_currency(principal_amount, 'INR', locale = 'en_IN'))
print("Annual Rate: ".ljust(20), annual_interest_rate , "%")
print("Loan Tenure: ".ljust(20), time_for_loan , "years")
print("Monthly EMI: ".ljust(20), format_currency(monthly_emi, 'INR', locale='en_IN'))
print("Total repayment: ".ljust(20), format_currency(total_repayment, 'INR', locale='en_IN'))
print("Total Interest: ".ljust(20), format_currency(total_interest, 'INR', locale='en_IN'))
print("Interest as percentage of principal", round(interest_as_percentage_of_principal,2), "%")
print("=========== LOAN SUMMARY ===========")



def monthly_breakdown(principal_amount, monthly_interest_rate,monthly_emi, number_of_monthly_payments):
    """Calculate the month-by-month loan repayment schedule."""

    if number_of_monthly_payments <= 0 or number_of_monthly_payments % 1 != 0:
        raise ValueError("Loan tenure must contain whole months")

    opening_balance = [principal_amount]
    interest_paid = []
    principal_repaid = []
    closing_balance = []
    i = 0

    while i < number_of_monthly_payments:
        interest_paid.append(opening_balance[i] * monthly_interest_rate)
        principal_repaid.append(monthly_emi - interest_paid[i])
        closing_balance.append(opening_balance[i] - principal_repaid[i])
        opening_balance.append(closing_balance[i])
        i += 1

    opening_balance.pop()

    return opening_balance, interest_paid, principal_repaid, closing_balance


opening_balance, interest_paid, principal_repaid, closing_balance = monthly_breakdown(principal_amount,monthly_interest_rate,monthly_emi,number_of_monthly_payments)

print("\n========== LOAN AMORTISATION SCHEDULE ==========\n")

print("Month".ljust(10),
      "Opening Balance".ljust(20),
      "Interest Paid".ljust(20),
      "Principal Repaid".ljust(20),
      "Closing Balance".ljust(20),
      "Monthly EMI".ljust(20))

print("-" * 100)

for i in range(len(opening_balance)):
    print(str(i+1).ljust(10),
          format(opening_balance[i], ".2f").ljust(20),
          format(interest_paid[i], ".2f").ljust(20),
          format(principal_repaid[i], ".2f").ljust(20),
          format(closing_balance[i], ".2f").ljust(20),
          format(monthly_emi, ".2f").ljust(20))

print("-" * 100)