def calculate_savings(income, expenses):

    savings = income - expenses

    if savings > 0:
        message = "Good! You are saving money."
    else:
        message = "Warning! Your expenses are too high."

    return savings, message