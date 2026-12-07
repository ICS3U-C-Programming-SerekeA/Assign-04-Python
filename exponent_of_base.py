# !usr/bin/env python3
# Created by: Sereke Asfeday
# Created on: 26, November 2026
# This program uses a for loop to calculate the exponent of a base number


def main():

    # welcoming the user and explaining what the program does
    print(
        "Welcome to the Power Calculator!\nThis program calculates a number raised to the power of another number."
        "\nYou can enter negative, positive, or decimal bases."
    )

    # Get  the base and exponet as string from user
    # Keep asking until the user enters a valid base
    while True:
        user_base_as_string = input("Enter your base number here: ")

        try:
            base_float = float(user_base_as_string)
            break

        except ValueError:
            print("{}, is not a valid number.".format(user_base_as_string))

    # Keep asking until the user enters a valid exponent
    while True:
        user_exponent_as_string = input("Enter your exponent here: ")

        try:
            exponent_int = float(user_exponent_as_string)
            break

        except ValueError:
            print("{}, is not a valid whole number.".format(user_exponent_as_string))

    # Check if the base is zero and the exponent is negative
    if base_float == 0 and exponent_int < 0:
        print("Error: Zero cannot have a negative exponent (1/0 is undefined).")

    else:
        # Initialize the answer
        answer = 1

        # Find the number of repetitions
        if exponent_int < 0:
            loop_count = exponent_int * -1
        else:
            loop_count = exponent_int

        # Use a for loop to multiply the base
        for counter in range(loop_count):
            answer = answer * base_float

        # Calculate the reciprocal for a negative exponent
        if exponent_int < 0:
            answer = 1 / answer
        # Display the final answer
        print(
            "{} raised to the power of {} = {:.3f} ".format(
                base_float, exponent_int, answer
            )
        )

        if exponent_int < 0:
            print(
                "{} raised to the power of {} = {:.3f} ".format(
                    base_float, exponent_int, answer
                )
            )
            print(
                "  {:.3f} is also equal to 1/{}^{} ".format(
                    answer,
                    exponent_int * -1,
                    base_float,
                )
            )


if __name__ == "__main__":
    main()
