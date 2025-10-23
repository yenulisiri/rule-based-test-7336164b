# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall perform basic arithmetic operations (addition, subtraction, multiplication, and division).",
      "The system shall allow users to input numbers through a keyboard.",
      "The system shall allow users to input numbers through on-screen buttons.",
      "The system shall instantly display calculation results.",
      "The system shall include a clear function to reset inputs.",
      "The system shall support decimal numbers for precision.",
      "The system shall implement error handling to prevent invalid operations (e.g., division by zero).",
      "The system shall support keyboard shortcuts for faster interaction.",
      "The system shall prevent unauthorized code execution."
    ],
    "non_functional_requirements": [
      "The system shall be lightweight.",
      "The system shall be efficient.",
      "The system shall provide a straightforward and intuitive interface.",
      "The system shall ensure near-instantaneous calculations without lag (performance).",
      "The system shall feature a simple, visually clear user interface (usability).",
      "The system shall be accessible to users of all levels (usability).",
      "The system shall support multi-platform compatibility (Windows, macOS, and Linux).",
      "The system shall run efficiently without requiring extensive system resources (resource efficiency).",
      "The system shall be reliable, handling large numbers and operations without unexpected crashes (reliability).",
      "The system shall be developed with scalability in mind, allowing for future enhancements without significant redesigns (scalability).",
      "The system shall be portable."
    ],
    "constraints": [
      "The initial scope is limited to basic arithmetic operations.",
      "The software must be compatible with Windows, macOS, and Linux platforms.",
      "The software must not require extensive system resources."
    ],
    "uml_entities": [
      {
        "name": "CalculatorUI",
        "attributes": [
          "displayValue: String"
        ],
        "methods": [
          "processInput(key: String)",
          "updateDisplay(value: String)"
        ]
      },
      {
        "name": "ArithmeticEngine",
        "attributes": [
          "operand1: Double",
          "operand2: Double",
          "operator: String",
          "result: Double"
        ],
        "methods": [
          "add(a: Double, b: Double): Double",
          "subtract(a: Double, b: Double): Double",
          "multiply(a: Double, b: Double): Double",
          "divide(a: Double, b: Double): Double",
          "validateOperation(divisor: Double): Boolean"
        ]
      }
    ],
    "relationships": [
      {
        "from": "CalculatorUI",
        "to": "ArithmeticEngine",
        "type": "association",
        "label": "uses"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "CalculatorUI",
          "type": "boundary"
        },
        {
          "name": "ArithmeticEngine",
          "type": "control"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "CalculatorUI",
          "message": "inputDigit(5)"
        },
        {
          "order": 2,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "updateDisplay(\"5\")"
        },
        {
          "order": 3,
          "from": "User",
          "to": "CalculatorUI",
          "message": "inputOperator(+)"
        },
        {
          "order": 4,
          "from": "CalculatorUI",
          "to": "ArithmeticEngine",
          "message": "setOperand1(5), setOperator(+)"
        },
        {
          "order": 5,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "updateDisplay(\"+\")"
        },
        {
          "order": 6,
          "from": "User",
          "to": "CalculatorUI",
          "message": "inputDigit(3)"
        },
        {
          "order": 7,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "updateDisplay(\"3\")"
        },
        {
          "order": 8,
          "from": "User",
          "to": "CalculatorUI",
          "message": "inputEquals()"
        },
        {
          "order": 9,
          "from": "CalculatorUI",
          "to": "ArithmeticEngine",
          "message": "setOperand2(3)"
        },
        {
          "order": 10,
          "from": "CalculatorUI",
          "to": "ArithmeticEngine",
          "message": "performCalculation()"
        },
        {
          "order": 11,
          "from": "ArithmeticEngine",
          "to": "ArithmeticEngine",
          "message": "calculate(5, +, 3)"
        },
        {
          "order": 12,
          "from": "ArithmeticEngine",
          "to": "CalculatorUI",
          "message": "returnResult(8)"
        },
        {
          "order": 13,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "updateDisplay(\"8\")"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "User",
          "alias": "A1"
        }
      ],
      "system_boundary": {
        "name": "Simple Calculator Software",
        "use_cases": [
          {
            "name": "Perform Basic Calculation",
            "alias": "UC1"
          },
          {
            "name": "Clear Inputs",
            "alias": "UC2"
          },
          {
            "name": "Handle Invalid Operation",
            "alias": "UC3"
          },
          {
            "name": "Utilize Keyboard Shortcuts",
            "alias": "UC4"
          }
        ]
      },
      "associations": [
        {
          "from": "A1",
          "to": "UC1"
        },
        {
          "from": "A1",
          "to": "UC2"
        },
        {
          "from": "A1",
          "to": "UC3"
        },
        {
          "from": "A1",
          "to": "UC4"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-7336164b/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-7336164b/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
