# def sub(a,b):
#     """ Returns the result of subtracting subtrahend from minuend."""
#     return a-b

# a=2
# b=1
# print(sub(a,b))


def subtract(a: int, b: int) -> int:
    """
    Returns the result of subtracting subtrahend from minuend.
    """
    return a - b


def main() -> None:
    a = 2
    b = 1
    result = subtract(a, b)
    print(result)


if __name__ == "__main__":
    main()
