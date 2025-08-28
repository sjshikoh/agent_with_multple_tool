from agents import function_tool

@function_tool
def plus(n1: int, n2: int)-> str:
    """
    This is plus function
    arg:
        n1:int
        n2:int
        return str
    """
    print("plus tool fire--->")
    return f"Your answer is {n1 + n2}"


@function_tool
def multiply(n1: int, n2: int)-> str:
    """
    This is multiply function
    arg:
        n1:int
        n2:int
        return str
    """
    print("multiply tool fire--->")
    return f"Your answer is {n1 * n2}"


@function_tool
def subtract(n1: int, n2: int)-> str:
    """
    This is subtract function
    arg:
        n1:int
        n2:int
        return str
    """
    print("subtract tool fire--->")
    return f"Your answer is {n1 - n2}"

