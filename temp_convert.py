#! /usr/bin/env python3
# created by : Adrian student
# Date : 30th NOV 2026
# This program has a function called fahrenheit(). This function
# lets you enter a temperature in degrees Celsius (as a decimal),
#  and converts and displays the temperature in Fahrenheit.


def Fahrenheit():
    # Get temperature in degree celsius from user
    temp_celsius = float(input("Enter the temperature in degree celsius : "))

    # convert the temperature from degree celsius to fahrenheit
    temp_fahrenheit = ((9 / 5) * temp_celsius) + 32

    # Displays the temperature to the user
    print(f"{temp_celsius}°C is equal to {temp_fahrenheit}°F")


def main():
    # call function fahrenheit () :
    Fahrenheit()


if __name__ == "__main__":
    main()
