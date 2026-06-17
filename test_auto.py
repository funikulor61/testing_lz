import unittest
from main import rashala

class Test_rashala(unittest.TestCase):

    def test_calculation_ok(self):
        self.assertEqual(rashala(1, 7, 5, 3, 9), 7.0)  
    
    def test_calculation_05ok(self):
        self.assertEqual(rashala(2, '4', 5, '4', 9), 9.0)

    def test_div_by_zero(self):
        self.assertEqual(rashala(1, 2, 5, 5, 4), "На ноль делить нельзя")

    def test_wrong_type(self):
        self.assertEqual(rashala("привет", 2, 3, 4, 5), "Вы задали не тот тип данных или у вас отрицательно число под корнем в поле действительных чисел")

if __name__ == '__main__':
    unittest.main()