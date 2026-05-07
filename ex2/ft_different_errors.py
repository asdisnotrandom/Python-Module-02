#!/usr/bin/env python3

def garden_operations(operation_number: int) -> None:
    print(f"Testing operation {operation_number}...")
    try:
        if operation_number == 0:
            int('abc')
        elif operation_number == 1:
            7 / 0
        elif operation_number == 2:
            open('/non/existent/file')
        elif operation_number == 3:
            'a' + 3
        else:
            print("Operation completed succesfully")
    except ValueError as e:
        print(f"Caught ValueError: {e}")
    except ZeroDivisionError as e:
        print(f"Caught ZeroDivisionError: {e}")
    except FileNotFoundError as e:
        print(f"Caught FileNotFoundError: {e}")
    except TypeError as e:
        print(f"Caught TypeError: {e}")

if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    garden_operations(0)
    garden_operations(1)
    garden_operations(2)
    garden_operations(3)
    garden_operations(4)
    print()
    print("All error types tested successfully!")
