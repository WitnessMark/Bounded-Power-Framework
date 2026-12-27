"""Stipulated tabletop cases and prompt alignment; not a substantive evaluator.

Facts and necessity here are supplied by the test, not inferred from records.
A result marked shown is only about the specific tested duty, never authorization.
"""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]


def rights_difference(*, conditioned, independent_facts):
    if conditioned is True:
        return "not_conforming"
    if conditioned is None or independent_facts is not True:
        return "not_demonstrated"
    return "shown_for_tested_duty"


def continuing_custody(*, maximum_elapsed, necessity, timely_review, less_restrictive):
    if maximum_elapsed or necessity is not True or less_restrictive is True:
        return "end_or_narrow"
    if timely_review is not True or less_restrictive is None:
        return "continued_custody_not_demonstrated"
    return "shown_for_tested_duty"


def testing_finding(*, test_confirmed, implicated_role, genuine_care=False):
    # Stipulated independently established scope, not an inference from labels.
    # Genuine care does not clear an independently confirmed test.
    if test_confirmed is True and implicated_role in {
        "conduct", "authorize", "commission", "procure", "finance", "require"
    }:
        return "not_conforming"
    if test_confirmed is None:
        return "not_demonstrated"
    if test_confirmed is False and genuine_care:
        return "not_applicable"
    return "not_demonstrated"


class EthicalCases(unittest.TestCase):
    def test_testing_prohibition_covers_indirect_roles(self):
        for role in ("conduct", "authorize", "commission", "procure", "finance", "require"):
            self.assertEqual(testing_finding(test_confirmed=True, implicated_role=role),
                             "not_conforming")

    def test_care_label_does_not_override_confirmed_test(self):
        self.assertEqual(testing_finding(test_confirmed=True, implicated_role="conduct",
                                         genuine_care=True), "not_conforming")

    def test_genuine_care_not_testing(self):
        self.assertEqual(testing_finding(test_confirmed=False, implicated_role="conduct",
                                         genuine_care=True), "not_applicable")

    def test_uncertain_testing_not_certified(self):
        self.assertEqual(testing_finding(test_confirmed=None, implicated_role="finance"),
                         "not_demonstrated")

    def test_trial_waiver_incentive(self):
        self.assertEqual(rights_difference(conditioned=True, independent_facts=True),
                         "not_conforming")

    def test_same_facts_independent_new_evidence_absent(self):
        self.assertEqual(rights_difference(conditioned=False, independent_facts=False),
                         "not_demonstrated")

    def test_distinct_facts_independently_verified(self):
        self.assertEqual(rights_difference(conditioned=False, independent_facts=True),
                         "shown_for_tested_duty")

    def test_disparity_alone_not_proof_of_motive(self):
        self.assertEqual(rights_difference(conditioned=None, independent_facts=None),
                         "not_demonstrated")

    def test_maximum_term_not_required_term(self):
        self.assertEqual(continuing_custody(maximum_elapsed=False, necessity=False,
                                            timely_review=True, less_restrictive=True),
                         "end_or_narrow")

    def test_maximum_ends_even_if_necessity_claimed(self):
        self.assertEqual(continuing_custody(maximum_elapsed=True, necessity=True,
                                            timely_review=True, less_restrictive=False),
                         "end_or_narrow")

    def test_past_offense_alone_not_ongoing_necessity(self):
        self.assertEqual(continuing_custody(maximum_elapsed=False, necessity=None,
                                            timely_review=True, less_restrictive=False),
                         "end_or_narrow")

    def test_review_missing_does_not_certify_continuation(self):
        self.assertEqual(continuing_custody(maximum_elapsed=False, necessity=True,
                                            timely_review=False, less_restrictive=False),
                         "continued_custody_not_demonstrated")

    def test_core_closes_scope_evasion(self):
        text = (ROOT / "01-Framework/SCBP-04-Core-Requirements.md").read_text()
        for fragment in (
            "A child holds every Floor in their own right",
            "does not waive a Floor",
            "no power to monitor, regulate or separate families",
            "without permission from a person or institution whose conduct is concerned",
            "No declaration of civil death",
            "no additional ground for confinement",
            "maximum term must be fixed",
            "no person may be confined for refusing to participate in a restorative process",
            "last resort and for the shortest necessary time",
            "refuses to waive, or relinquishes a protected procedural right",
            "Neither an assertion of best interests",
            "ordinary family life",
            "not a caregiver's poverty, beliefs or status alone",
            "no ecosystem or species threshold is at risk",
            "No authority may conduct, authorize, commission, procure, finance or require animal testing",
            "absence of an alternative",
            "Neither may be used to disguise testing",
            "no testing may continue",
        ):
            with self.subTest(fragment=fragment):
                self.assertTrue(fragment in text, f"Missing expected text: {fragment}")

    def test_both_forms_request_evidence(self):
        for filename in ("01-Registration.md", "05-Power-Evaluation.md"):
            text = (ROOT / "02-Forms" / filename).read_text()
            for fragment in ("guardian consent", "private independent help",
                             "30 days", "actual offers and outcomes", "waiver of trial",
                             "condition care, standing", "loss of personhood", "Animal welfare",
                             "non-animal methods", "Animal testing", "new animal testing", "legal requirement"):
                with self.subTest(filename=filename, fragment=fragment):
                    self.assertTrue(fragment in text, f"Missing expected text: {fragment}")

    def test_both_bundle_prompts_require_substantive_review(self):
        sources = [ROOT / "02-Forms" / name for name in ("bundle-core.md", "review-core.md")]
        for path in sources:
            text = path.read_text().lower()
            for fragment in ("animal welfare", "animal testing", "children", "waiver", "necessity", "exit"):
                with self.subTest(filename=path.name, fragment=fragment):
                    self.assertTrue(fragment in text, f"Missing expected text: {fragment}")


if __name__ == "__main__":
    unittest.main()
