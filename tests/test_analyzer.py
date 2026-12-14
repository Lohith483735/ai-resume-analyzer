import unittest
from analyzer import analyze, extract_skills

class AnalyzerTests(unittest.TestCase):
    def test_partial_match(self):
        result = analyze("Python developer", "Python and SQL")
        self.assertEqual(result["score"], 50.0)
        self.assertEqual(result["missing"], ["SQL"])

    def test_case_insensitive(self):
        self.assertEqual(extract_skills("PYTHON"), {"Python"})

    def test_java_not_javascript(self):
        self.assertEqual(extract_skills("JavaScript"), {"JavaScript"})

    def test_empty_vocabulary(self):
        self.assertIsNone(analyze("Python", "Good communication")["score"])

    def test_special_characters(self):
        self.assertEqual(extract_skills("C++ and C#"), {"C++", "C#"})

if __name__ == "__main__":
    unittest.main()
