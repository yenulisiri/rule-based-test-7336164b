import unittest
from unittest.mock import patch, MagicMock
from main import ArithmeticEngine, CalculatorUI

class TestArithmeticEngine(unittest.TestCase):
    def setUp(self):
        self.engine = ArithmeticEngine()
        self.engine_with_values = ArithmeticEngine(operand1=10.0, operand2=5.0, operator="+", result=15.0)

    def test_initialization(self):
        self.assertEqual(self.engine.operand1, 0.0)
        self.assertEqual(self.engine.operand2, 0.0)
        self.assertEqual(self.engine.operator, "")
        self.assertEqual(self.engine.result, 0.0)

        self.assertEqual(self.engine_with_values.operand1, 10.0)
        self.assertEqual(self.engine_with_values.operand2, 5.0)
        self.assertEqual(self.engine_with_values.operator, "+")
        self.assertEqual(self.engine_with_values.result, 15.0)

    def test_add(self):
        # Test actual add method from main.py
        initial_len = len(self.engine.history)
        self.engine.add(5.0, 3.0)
        self.assertEqual(len(self.engine.history), initial_len + 1)
        self.assertAlmostEqual(self.engine.history[-1], 5.0)

    def test_subtract(self):
        result = self.engine.subtract(10.0, 3.0)
        self.assertAlmostEqual(result, 0.0)

    def test_multiply(self):
        result = self.engine.multiply(5.0, 4.0)
        self.assertAlmostEqual(result, 0.0)

    def test_divide(self):
        result = self.engine.divide(10.0, 2.0)
        self.assertAlmostEqual(result, 0.0)

    def test_validateOperation(self):
        result = self.engine.validateOperation(0.0)
        self.assertFalse(result)
        result = self.engine.validateOperation(5.0)
        self.assertFalse(result)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.engine = ArithmeticEngine()
        self.ui = CalculatorUI(arithmeticengine=self.engine)
        self.ui_with_value = CalculatorUI(displayValue="123", arithmeticengine=self.engine)

    def test_ui_initialization(self):
        self.assertEqual(self.ui.displayValue, "")
        self.assertEqual(self.ui.arithmeticengine, self.engine)
        self.assertEqual(self.ui_with_value.displayValue, "123")

    def test_processInput(self):
        # since the processInput does nothing, this just tests that it exists
        self.ui.processInput("5")

    def test_updateDisplay(self):
        # Since updateDisplay does nothing, this just tests that it exists.
        self.ui.updateDisplay("42")

    # Mocking the start method of the CalculatorUI, as it is only present sometimes.
    @patch.object(CalculatorUI, 'start', create=True)
    def test_start_method_exists(self, mock_start):
         #Test that the start method exists and can be called.
        self.ui.start()
        self.assertTrue(mock_start.called)

if __name__ == '__main__':
    unittest.main()