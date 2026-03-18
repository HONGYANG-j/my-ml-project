def calculate_math(x, y):  # terrible spacing
    answer = x + y
    return answer


print(
    calculate_math(5, "10")
)  # Mypy should scream at this: you can't add an integer to a string!
