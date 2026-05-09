def bin_to_dec(b: str) -> int:
    result = 0
    for digit in b:
        if digit not in "01":
            raise ValueError("Invalid binary digit")
        result = result * 2 + int(digit)
    return result

def dec_to_bin(n: int) -> str:
    if n == 0:
        return "0"
    result = ""
    while n > 0:
        result = str(n % 2) + result
        n //= 2
    return result

Keep_Running = True

while Keep_Running:
    choice = int(input(
    """
    Choose an Operation:-
    Binary to Decimal (Press 1)
    Decimal to Binary (Press 2)
    To Exit (Press 3)
    """
    ))

    if choice == 1:
        value = input("Enter the Binary Value to Convert: ")
        print("Decimal:", bin_to_dec(value))
    elif choice == 2:
        value = int(input("Enter the Decimal Value to Convert: "))
        print("Binary:", dec_to_bin(value))
    elif choice == 3:
        Keep_Running = False
    else:
        print("Invalid choice! Try again.")
