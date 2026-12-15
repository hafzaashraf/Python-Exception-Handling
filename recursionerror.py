
def repeat():
    repeat()

try:
    repeat()

except RecursionError:
    print("Error: Maximum recursion depth exceeded.")
