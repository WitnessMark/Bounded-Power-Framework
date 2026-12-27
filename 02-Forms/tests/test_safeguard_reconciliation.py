"""Synthetic negative tests for development v1.0.2; not substantive findings."""
import re
import unittest
import test_audit_hardening as h


class SafeguardSchedules(h.AuditHardening):
    """Use the current-form synthetic authorization; do not restamp old fixtures."""

    def test_missing_harm_category(self):
        self.assert_error(re.sub(r"^\| bodily \|.*\n", "", self.auth(), flags=re.M), "every harm category")

    def test_invented_classification(self):
        self.assert_error(self.auth().replace("| bodily | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |",
            "| bodily | UNKNOWN | UNKNOWN | UNKNOWN | negligible | UNKNOWN |"), "invalid harm classification")

    def test_low_is_not_absence_of_evidence(self):
        self.assert_error(self.auth().replace("| bodily | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |",
            "| bodily | UNKNOWN | UNKNOWN | UNKNOWN | low | [S1] |"), "low harm cannot rest on an unknown")

    def test_serious_needs_evidence(self):
        self.assert_error(self.auth().replace("| bodily | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |",
            "| bodily | pathway | severe | other contributors | serious | no source |"), "assessed classification needs evidence")

    def test_missing_ecology_group_test(self):
        self.assert_error(re.sub(r"^\| E1 \| Own contribution \|.*\n", "", self.auth(), flags=re.M), "eleven ecological tests exactly once")

    def test_duplicate_ecology_test(self):
        row = "| E1 | Own contribution | UNKNOWN | not_demonstrated | UNKNOWN |"
        self.assert_error(self.auth().replace(row, row+"\n"+row), "eleven ecological tests exactly once")

    def test_unknown_ecology_cannot_conform(self):
        row = "| E1 | Own contribution | UNKNOWN | not_demonstrated | UNKNOWN |"
        self.assert_error(self.auth().replace(row, row.replace("not_demonstrated","conforming").replace("conforming | UNKNOWN","conforming | [S1]")), "unknown evidence cannot support conforming")

    def test_known_repair_failure_cannot_be_hidden_by_unknown_boundary(self):
        row = "| E1 | Reversible damage and repair | UNKNOWN | not_demonstrated | UNKNOWN |"
        text = self.auth().replace(row, "| E1 | Reversible damage and repair | Documented uncorrected loss [S1] | not_conforming | [S1] |")
        self.assert_error(text, "B6 ecological summary must be no")
        self.assert_error(text, "known ecological nonconformance cannot be hidden")

    def test_disposal_test_cannot_be_omitted(self):
        self.assert_error(re.sub(r"^\| E1 \| Safe handling and disposal \|.*\n", "", self.auth(), flags=re.M),
                          "eleven ecological tests exactly once")

    def test_disposal_failure_must_drive_floor_summary(self):
        row = "| E1 | Safe handling and disposal | UNKNOWN | not_demonstrated | UNKNOWN |"
        text = self.auth().replace(row,
            "| E1 | Safe handling and disposal | Verified absence of a funded safe route [S1] | not_conforming | [S1] |")
        self.assert_error(text, "B6 ecological summary must be no")
        self.assert_error(text, "known ecological nonconformance cannot be hidden")

    def test_unverified_disposal_is_not_conforming(self):
        row = "| E1 | Safe handling and disposal | UNKNOWN | not_demonstrated | UNKNOWN |"
        self.assert_error(self.auth().replace(row, row.replace("not_demonstrated", "conforming").replace(
            "conforming | UNKNOWN", "conforming | [S1]")), "unknown evidence cannot support conforming")

    def test_animal_test_cannot_be_omitted(self):
        self.assert_error(re.sub(r"^\| E1 \| Animal welfare \|.*\n", "", self.auth(), flags=re.M),
                          "eleven ecological tests exactly once")

    def test_animal_failure_separate_from_unknown_ecological_boundary(self):
        row = "| E1 | Animal welfare | UNKNOWN | not_demonstrated | UNKNOWN |"
        t = self.auth().replace(row, "| E1 | Animal welfare | Verified avoidable suffering [S1] | not_conforming | [S1] |")
        self.assert_error(t, "B6 ecological summary must be no")
        self.assert_error(t, "known ecological nonconformance cannot be hidden")

    def test_animal_testing_test_cannot_be_omitted(self):
        self.assert_error(re.sub(r"^\| E1 \| Animal testing \|.*\n", "", self.auth(), flags=re.M),
                          "eleven ecological tests exactly once")

    def test_confirmed_testing_cannot_be_hidden_by_other_ecological_unknowns(self):
        row = "| E1 | Animal testing | UNKNOWN | not_demonstrated | UNKNOWN |"
        t = self.auth().replace(row, "| E1 | Animal testing | Verified testing contractor [S1] | not_conforming | [S1] |")
        self.assert_error(t, "B6 ecological summary must be no")
        self.assert_error(t, "known ecological nonconformance cannot be hidden")

    def test_unknown_animal_testing_cannot_conform(self):
        row = "| E1 | Animal testing | UNKNOWN | not_demonstrated | UNKNOWN |"
        self.assert_error(self.auth().replace(row, row.replace("not_demonstrated", "conforming").replace(
            "conforming | UNKNOWN", "conforming | [S1]")), "unknown evidence cannot support conforming")

    def test_recurring_report_requires_source(self):
        self.assert_error(self.auth().replace("| UNKNOWN | unknown | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |",
            "| A report | reported | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |"), "event needs a source")

    def test_missing_actual_response(self):
        self.assert_error(self.auth().replace("- Actual response, cessation, correction and renewal evidence: UNKNOWN", ""),
                          "B9a requires Actual response")

# Avoid re-running the parent suite: unittest only counts these additional tests.
for attr in dir(h.AuditHardening):
    if attr.startswith("test_") and attr not in SafeguardSchedules.__dict__:
        setattr(SafeguardSchedules, attr, None)

if __name__ == "__main__":
    unittest.main()
