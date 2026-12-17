import unittest
import transform


class TestStringMethods(unittest.TestCase):

    def test_is_upper(self):
        sting = transform.to_upper_case("hello")
        self.assertEqual(sting, "HELLO")

    def test_is_lower(self):
        sting = transform.to_lower_case("HELLO")
        self.assertEqual(sting, "hello")

    def test_is_capitalize(self):
        sting = transform.to_capitalize("HELLO")
        self.assertEqual(sting, "Hello")

    def test_empty_string(self):
        self.assertEqual(transform.to_upper_case(""), "")
        self.assertEqual(transform.to_lower_case(""), "")
        self.assertEqual(transform.to_capitalize(""), "")


if __name__ == '__main__':
    unittest.main()
