#!/usr/bin/env python3
# Created by: Sereke Asfeday
# Created on: 26, November 2026
# This program uses a for loop to calculate the exponent of a base number


def main():
    print("Welcome to the Power Calculator!")
    print("This program calculates a number raised to the power of another number.")
    print("You can enter positive, negative, or decimal bases.")

    # Use
    while True:
        user_base_as_string = input("Enter your base number: ")
        try:
            base_num = float(user_base_as_string)
            break
        except ValueError:
            print("{}, is not a valid number.".format(user_base_as_string))

    while True:
        user_exponent_as_string = input("Enter your exponent: ")
        try:
            exponent_int = int(user_exponent_as_string)
            break
        except ValueError:
            print("{}, is not a valid whole number.".format(user_exponent_as_string))

    # Calculate the answer
    if exponent_int == 0:
        answer = 1
    elif base_num == 0:
        if exponent_int < 0:
            print("Undefined. Zero cannot have a negative exponent (1/0).")
            return
        else:
            answer = 0
    else:
        answer = 1
        loop_count = abs(exponent_int)

        for counter in range(loop_count):
            answer = answer * base_num

        if exponent_int < 0:
            answer = 1 / answer
            print(
                "This is the answer in fraction form: 1/{}^{}.".format(
                    base_num, abs(exponent_int)
                )
            )

    # Unindented so it runs for ALL valid calculations
    print(
        "{} raised to the power of {} is equal to {}.".format(
            base_num, exponent_int, answer
        )
    )


if __name__ == "__main__":
    main()
