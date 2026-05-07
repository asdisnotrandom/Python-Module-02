#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    print(f"Input data is '{temp_str}'")
    int(temp_str)
    print(f"Temperature is now {temp_str}°C")
    return temp_str

def test_temperature(val_t: str) -> None:
    try:
        temperature = input_temperature(val_t)
    except Exception as e:
        print(f"Caught input_temperature error: {e}")


if __name__ == "__main__":
    test_temperature('25')
    print()
    test_temperature('abc')
    print()
    print("All tests completed - program didn't crash!")