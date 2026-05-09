#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    print(f"Input data is '{temp_str}'")
    int_temp: int = int(temp_str)
    print(f"Temperature is now {int_temp}°C")
    print()
    return int_temp


def test_temperature() -> None:
    test_vals: list = [
        '25',
        'abc'
    ]
    for val in test_vals:
        try:
            input_temperature(val)
        except Exception as e:
            print(f"Caught input_temperature error: {e}")


if __name__ == "__main__":
    print("=== Garden Temperature ===")
    print()
    test_temperature()
    print()
    print("All tests completed - program didn't crash!")
