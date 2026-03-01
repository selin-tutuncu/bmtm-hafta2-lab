import pytest
from src.calculator import Calculator

# --- MUTLAK DEĞER (ABSOLUTE) TESTLERİ ---

def test_absolute_positive():
    calc = Calculator()
    assert calc.absolute(10) == 10 # 1. Test: Pozitif tam sayı

def test_absolute_negative():
    calc = Calculator()
    assert calc.absolute(-25) == 25 # 2. Test: Negatif tam sayı

def test_absolute_float():
    calc = Calculator()
    assert calc.absolute(-3.14) == 3.14 # 3. Test: Negatif ondalıklı sayı

def test_absolute_zero():
    calc = Calculator()
    assert calc.absolute(0) == 0 # 4. Test: Sıfır durumu

def test_absolute_large_number():
    calc = Calculator()
    assert calc.absolute(-99999999) == 99999999 # 5. Test: Çok büyük sayı

# --- FAKTÖRİYEL (FACTORIAL) TESTLERİ ---

def test_factorial_zero():
    calc = Calculator()
    assert calc.factorial(0) == 1 # 6. Test: 0! (Özel durum)

def test_factorial_one():
    calc = Calculator()
    assert calc.factorial(1) == 1 # 7. Test: 1!

def test_factorial_large():
    calc = Calculator()
    assert calc.factorial(5) == 120 # 8. Test: 5! = 120

def test_factorial_negative_error():
    calc = Calculator()
    # 9. Test: Negatif sayı hata kontrolü (Bölüm 1.1-b gereksinimi)
    with pytest.raises(ValueError):
        calc.factorial(-5)

def test_factorial_type_error():
    calc = Calculator()
    # 10. Test: Ondalıklı sayı hata kontrolü (Bölüm 1.1-b gereksinimi)
    with pytest.raises(TypeError):
        calc.factorial(2.5)