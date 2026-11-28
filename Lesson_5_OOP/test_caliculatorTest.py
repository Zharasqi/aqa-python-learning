class Calculator:
    def calculator(a:int, b:int):
        return a-b


def test_calculator_two_positive_number():
    assert Calculator.calculator(5, 3) == 2

def test_calculator_negative_result():
    assert Calculator.calculator(2, 5) == -3

def test_calculator_subtraction_of_zero():
    assert Calculator.calculator(7, 0) == 7
