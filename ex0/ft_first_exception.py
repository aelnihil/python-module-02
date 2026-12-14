def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    print("=== Garden Temperature ===", end="\n\n")
    print("Input data is '25'")
    print(f"Temperatue is now {input_temperature('25')}°C", end="\n\n")
    print("Input data is 'abc'")
    try:
        print(f"Temperatue is now {input_temperature('abc')}°C", end="\n\n")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}", end="\n\n")
    finally:
        print("All tests completed - program didn't crach!")


if __name__ == "__main__":
    test_temperature()
