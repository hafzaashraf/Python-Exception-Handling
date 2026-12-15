
import math

try:
    number = 10000

    result = math.exp(number)

    print("Result:", result)

except OverflowError:
    print("Error: Number is too large.")

else:
    print("Calculation completed successfully.")

finally:
    print("Program execution completed.")
