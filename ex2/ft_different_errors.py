def garden_operations(operation_number: int) -> None:
    errors = {
        0: lambda: int("abc"),
        1: lambda: 10 / 0,
        2: lambda: open("/non/existent/file"),
        3: lambda: "aziz" + 18,
        4: lambda: 1 + 1 and print("Operation completed successfully", end="\n\n"),
    }
    if (operation_number > 4 or operation_number < 0):
        return
    print(f"Testing operation {operation_number}...")
    errors[operation_number]()


def test_error_types() -> None:
    print("== Garden Error Types Demo ==")
    i = 0
    while i < 5:
        try:
            garden_operations(i)
        except ValueError as e:
            print(f"Caught ValueError: {e}")
        except ZeroDivisionError as e:
            print(f"Caught ZeroDivisionError: {e}")
        except FileNotFoundError as e:
            print(f"Caught FileNotFoundError: {e}")
        except TypeError as e:
            print(f"Caught TypeError: {e}")
        i += 1


if __name__ == "__main__":
    test_error_types()
    print("All Error types tested successfully!")
