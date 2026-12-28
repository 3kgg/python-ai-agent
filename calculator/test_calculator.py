#!/usr/bin/env python3

from pkg.calculator import Calculator

def test_plus():
    calc = Calculator()
    print("Testing + operator:")
    
    # Test simple addition
    result = calc.evaluate("3 + 5")
    print(f"3 + 5 = {result}")
    
    # Test with more complex expressions
    result = calc.evaluate("10 + 20 + 30")
    print(f"10 + 20 + 30 = {result}")
    
    # Test with parentheses (if supported)
    try:
        result = calc.evaluate("(5 + 3) * 2")
        print(f"(5 + 3) * 2 = {result}")
    except Exception as e:
        print(f"Error with parentheses: {e}")

if __name__ == "__main__":
    test_plus()