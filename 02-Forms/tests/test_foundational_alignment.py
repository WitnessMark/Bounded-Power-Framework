"""Stipulated structural cases, not a live authorization or a compliance checker."""
from dataclasses import dataclass, replace
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class Structure:
    # Each fact stands for evidence already independently established.
    comparison_evidenced: bool = True
    smaller_capable: bool = False
    necessary: bool = True
    independent_capacity: bool = True
    single_provider_unavoidable: bool = False
    tested_public_transfer: bool = False
    terminable_mutual_aid: bool = False
    separate_current_grants: bool = True
    independent_local_stop: bool = True
    interface_limits_preserve_replacement: bool = True
    caps_demonstrated: bool = True
    minor_demonstrated: bool = False
    refusal_test: bool = True
    floor_readiness_needed: bool = False
    separately_bounded_readiness: bool = True

    def structural_findings(self):
        """Only the conditions examined here; an empty set is not authorization."""
        failed = set()
        if self.smaller_capable or not self.comparison_evidenced:
            failed.add("3.B.2")
        if self.necessary and not (
            self.independent_capacity
            or (self.single_provider_unavoidable
                and (self.tested_public_transfer or self.terminable_mutual_aid))
        ):
            failed.add("3.B.2")
        if not self.separate_current_grants:
            failed.add("3.B.3")
        if not (self.independent_local_stop and self.interface_limits_preserve_replacement):
            failed.add("3.B.4")
        if not self.caps_demonstrated and not self.minor_demonstrated:
            failed.add("3.B.5")
        if not self.refusal_test:
            failed.add("3.A.7")
        if self.floor_readiness_needed and not self.separately_bounded_readiness:
            failed.add("3.A.9")
        return failed


class FoundationalCases(unittest.TestCase):
    def test_smaller_capable_structure(self):
        self.assertIn("3.B.2", Structure(smaller_capable=True).structural_findings())

    def test_absent_comparison_not_evidence_of_smallest_unit(self):
        self.assertIn("3.B.2", Structure(comparison_evidenced=False).structural_findings())

    def test_two_names_under_same_control(self):
        self.assertIn("3.B.2", Structure(independent_capacity=False).structural_findings())

    def test_independent_capacity(self):
        self.assertEqual(Structure().structural_findings(), set())

    def test_unavoidable_provider_needs_actual_arrangement(self):
        base = Structure(independent_capacity=False, single_provider_unavoidable=True)
        self.assertIn("3.B.2", base.structural_findings())
        self.assertEqual(replace(base, tested_public_transfer=True).structural_findings(), set())
        self.assertEqual(replace(base, terminable_mutual_aid=True).structural_findings(), set())

    def test_transfer_does_not_excuse_avoidable_concentration(self):
        self.assertIn("3.B.2", Structure(independent_capacity=False,
                      tested_public_transfer=True).structural_findings())

    def test_coordinator_does_not_renew_constituents(self):
        self.assertIn("3.B.3", Structure(separate_current_grants=False).structural_findings())

    def test_local_stop_cannot_depend_on_coordinator(self):
        self.assertIn("3.B.4", Structure(independent_local_stop=False).structural_findings())

    def test_scarcity_cannot_entrench_provider(self):
        self.assertIn("3.B.4", Structure(interface_limits_preserve_replacement=False).structural_findings())

    def test_minor_relief_is_not_a_stop_exception(self):
        base = Structure(caps_demonstrated=False, refusal_test=False)
        self.assertEqual(base.structural_findings(), {"3.B.5", "3.A.7"})
        self.assertEqual(replace(base, minor_demonstrated=True).structural_findings(), {"3.A.7"})

    def test_readiness_is_not_general_power(self):
        self.assertIn("3.A.9", Structure(floor_readiness_needed=True,
                      separately_bounded_readiness=False).structural_findings())

    def test_form_evidence(self):
        for name in ("01-Registration.md", "05-Power-Evaluation.md"):
            with self.subTest(form=name):
                form = (ROOT / "02-Forms" / name).read_text()
                for term in ("Smallest capable unit and redundancy", "Coordination and scarcity",
                             "common dependencies", "resource caps", "local stop"):
                    self.assertIn(term.lower(), form.lower())

    def test_bundle_review_evidence(self):
        for name in ("bundle-core.md", "review-core.md"):
            with self.subTest(bundle=name):
                source = (ROOT / "02-Forms" / name).read_text().lower()
                for term in ("smallest capable unit", "independent redundancy", "resource caps", "local stop"):
                    self.assertIn(term, source)
                self.assertIn("refus", source)


if __name__ == "__main__":
    unittest.main()
