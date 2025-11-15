from calculator.calculator import Calculator
class TestCalculator:
    def test_add(self):
        a = 4321
        b = 1234
        cal = Calculator()
        result = cal.add(a, b)
        expected = 5555
        assert result == expected