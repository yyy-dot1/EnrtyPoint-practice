import unittest

def add(a,b):
	return a + b

class TestAddFunction(unittest.TestCase):
	def test_positive_numbers(self):
		expected = 5
		actual = add(2,3)
		self.assertEqual(actual,expected,"正の加算に失敗しました")

	def test_negative_numbers(self):
		expected = -5
		actual = add(-2,-3)
		self.assertEqual(actual,expected,"負の数の加算に失敗しました")
	print("スクリプトの主な処理を実行")

if __name__ == "__main__":
	print("単体テストスタート")

	unittest.main(failfast= False,exit=False)
	print("テスト終了")
