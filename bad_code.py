def calculate_math(x: int, y: int) -> int:  # terrible spacing
    answer = x + y
    return answer


print(
    calculate_math(5, 10)
)  # Mypy should scream at this: you can't add an integer to a string!
