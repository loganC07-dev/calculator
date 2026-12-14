from batch_calculator import process_calculation

def test_process_calculation_add():
    assert process_calculation("add", "10", "20") == ("OK", 30, "") # Normal
    assert process_calculation(" add ", " 10 ", " 30 ") == ("OK", 40, "") # Whitespace
    assert process_calculation("add", "-10", "-25") == ("OK", -35, "") # Negatives
    assert process_calculation("add", "10.5", "0.5") == ("OK", 11, "") # Floats 

def test_process_calculation_subtract():
    assert process_calculation("subtract", "10", "20") == ("OK", -10, "") # Normal
    assert process_calculation("  subtract  ", " 10 ", " 30 ") == ("OK", -20, "") # Whitespace
    assert process_calculation("subtract", "-10", "-25") == ("OK", 15, "") # Negatives
    assert process_calculation("subtract", "10.5", "0.5") == ("OK", 10, "") # Floats 

def test_process_calculation_multiply():
    assert process_calculation("multiply", "10", "20") == ("OK", 200, "") # Normal
    assert process_calculation(" multiply ", " 10 ", " 30 ") == ("OK", 300, "") # Whitespace
    assert process_calculation(" multiply ", "-10", "-25") == ("OK", 250, "") # Negatives
    assert process_calculation("multiply", "10.5", "0.5") == ("OK", 5.25, "") # Floats 

def test_process_calculation_divide():
    assert process_calculation("divide", "10", "20") == ("OK", 10/20, "") # Normal
    assert process_calculation(" divide ", " 10 ", " 30 ") == ("OK", 10/30, "") # Whitespace
    assert process_calculation("divide", "-10", "-25") == ("OK", -10/-25, "") # Negatives
    assert process_calculation("divide", "10.5", "0.5") == ("OK", 10.5/0.5, "") # Floats 

def test_unkown_operations():
    assert process_calculation("hello!", "10", "20") == ("ERROR", "", "UNKNOWN_OPERATION") 
    assert process_calculation("", "10", "20") == ("ERROR", "", "UNKNOWN_OPERATION") #Empty

def test_process_divide_zero():
    assert process_calculation("divide", "10", "0") == ("ERROR", "", "DIVISION_BY_ZERO")

def test_invalid_number():
    assert process_calculation("divide", "one hundred", "-25") == ("ERROR", "", "INVALID_NUMBER")

def test_error_order():
    assert process_calculation("hello!", "twenty", "20") == ("ERROR", "", "UNKNOWN_OPERATION")
    assert process_calculation("divide", "a million", "0") == ("ERROR", "", "INVALID_NUMBER")
