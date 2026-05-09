#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    print(f"Input data is '{temp_str}'")
    int_temp: int = int(temp_str)
    if int_temp > 40:
        raise ValueError(f"{int_temp}°C is too hot for plants (max 40°C)")
    elif int_temp < 0:
        raise ValueError(f"{int_temp}°C is too cold for plants (min 0°C)")
    print(f"Temperature is now {int_temp}°C")
    print()
    return int_temp


def test_temperature() -> None:
    test_vals: list = [
        '25',
        'abc',
        '100',
        '-50'
    ]
    for val in test_vals:
        try:
            input_temperature(val)
        except Exception as e:
            print(f"Caught input_temperature error: {e}")
            print()


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===")
    print()
    test_temperature()
    print("All tests completed - program didn't crash!")
