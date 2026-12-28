import unittest

from nl_job_radar.classify import classify
from nl_job_radar.evaluate import DEFAULT_LABELS, evaluate, load


class ClassifyTest(unittest.TestCase):
    def test_a_plus_is_not_required(self):
        result = classify("Developer\nEnglish required, Dutch is a plus.")
        self.assertEqual(result.required, ["english"])
        self.assertEqual(result.optional, ["dutch"])

    def test_nationality_of_a_company_is_not_a_language(self):
        self.assertEqual(classify("Developer\nJoin a Dutch company.").required, [])

    def test_senior_colleagues_do_not_make_the_role_senior(self):
        self.assertEqual(classify("Developer\nSenior colleagues coach you.").seniority, "unspecified")

    def test_years_decide_when_the_title_says_nothing(self):
        self.assertEqual(classify("Developer\n6 years of experience.").seniority, "senior")

    def test_java_is_not_found_inside_javascript(self):
        self.assertEqual(classify("Developer\nJavaScript only.").tools, ["JavaScript"])

    def test_accuracy_does_not_drop(self):
        scores = evaluate(load(DEFAULT_LABELS))["scores"]
        for name, score in scores.items():
            self.assertGreaterEqual(score, 0.95, name)


if __name__ == "__main__":
    unittest.main()
