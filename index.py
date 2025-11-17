# improved_square_root_calculator.py

import math
import cmath

def calculate_real_square_root(number):
    """Calculate square root for non-negative real numbers."""
    return math.sqrt(number)

def calculate_complex_square_root(number):
    """Calculate square root for any number (including negatives)."""
    return cmath.sqrt(number)

def main():
    print("🔢 Advanced Square Root Calculator")
    print("----------------------------------")

    while True:
        try:
            choice = input("\nDo you want (R)eal roots only or (C)omplex roots? [R/C]: ").strip().lower()

            number = float(input("Enter a number: "))

            if choice == "r":
                if number < 0:
                    print("❌ Error: Cannot calculate real square root of a negative number.")
                else:
                    result = calculate_real_square_root(number)
                    print(f"✅ The real square root of {number} is {result:.4f}")
            elif choice == "c":
                result = calculate_complex_square_root(number)
                print(f"✅ The complex square root of {number} is {result}")
            else:
                print("⚠️ Invalid choice. Please enter 'R' or 'C'.")

        except ValueError:
            print("❌ Invalid input. Please enter a numeric value.")

        again = input("\nDo you want to calculate another square root? [Y/N]: ").strip().lower()
        if again != "y":
            print("👋 Thanks for using the Square Root Calculator. Goodbye!")
            break

if __name__ == "__main__":
    main()
