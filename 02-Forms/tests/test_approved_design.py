"""Fictional closure cases for the development proposal, never authorization.

Each fact represents stipulation, not scientific verification or assessment of
a real authority. This deliberately separates a prerequisite from an outcome.
"""
from dataclasses import dataclass, replace
from pathlib import Path
import unittest

from test_hostile_control import HostileControl

ROOT = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class Lifecycle:
    # None means the relevant applicability has not been demonstrated.
    serious_ecological_risk: bool | None = True
    legacy_material: bool = False
    lawful_safe_route: bool = True
    cost_independently_supported: bool = True
    provision_secured_before_risk: bool = True
    legacy_provision_available: bool = True
    available_without_final_holder_payment: bool = True
    provision_survives_ending_and_insolvency: bool = True
    separate_grants_and_caps: bool = True
    actual_handling_evidenced: bool = True

    def pregrant(self):
        if self.serious_ecological_risk is None:
            return "not_demonstrated"
        if not self.serious_ecological_risk:
            return "not_applicable"
        secured = (self.legacy_provision_available if self.legacy_material
                   else self.provision_secured_before_risk)
        if all((self.lawful_safe_route, self.cost_independently_supported, secured,
                self.available_without_final_holder_payment,
                self.provision_survives_ending_and_insolvency,
                self.separate_grants_and_caps)):
            return "demonstrated_prerequisite"
        return "not_demonstrated"

    def continuation(self):
        # Not evidence of wrongdoing: in an adopter non-demonstration triggers
        # the proof duty. No determination about other Core prerequisites.
        if self.pregrant() == "not_applicable":
            return "not_applicable"
        return ("shown_for_tested_duty" if
                self.pregrant() == "demonstrated_prerequisite"
                and self.actual_handling_evidenced else "pause_risk_creating_operation")


class ApprovedDesignCases(unittest.TestCase):
    def test_no_final_payment_route(self):
        self.assertEqual(Lifecycle(available_without_final_holder_payment=False).pregrant(),
                         "not_demonstrated")

    def test_later_fee_not_assurance_at_supply(self):
        self.assertEqual(Lifecycle(provision_secured_before_risk=False).pregrant(),
                         "not_demonstrated")

    def test_available_money_but_no_safe_handling_route(self):
        self.assertEqual(Lifecycle(lawful_safe_route=False).pregrant(), "not_demonstrated")

    def test_expired_power_or_insolvent_provider_preserves_provision(self):
        base = Lifecycle()
        self.assertEqual(base.pregrant(), "demonstrated_prerequisite")
        self.assertEqual(replace(base, provision_survives_ending_and_insolvency=False).pregrant(),
                         "not_demonstrated")

    def test_existing_material_needs_accessible_route_not_retroactive_charge(self):
        base = Lifecycle(legacy_material=True, provision_secured_before_risk=False)
        self.assertEqual(base.pregrant(), "demonstrated_prerequisite")
        self.assertEqual(replace(base, legacy_provision_available=False).pregrant(),
                         "not_demonstrated")

    def test_paid_reserve_does_not_prove_disposal_occurred(self):
        base = Lifecycle(actual_handling_evidenced=False)
        self.assertEqual(base.pregrant(), "demonstrated_prerequisite")
        self.assertEqual(base.continuation(), "pause_risk_creating_operation")

    def test_disposal_arrangement_does_not_grant_collection_authority(self):
        self.assertEqual(Lifecycle(separate_grants_and_caps=False).pregrant(), "not_demonstrated")

    def test_uncertain_risk_is_not_inapplicable(self):
        self.assertEqual(Lifecycle(serious_ecological_risk=None).pregrant(), "not_demonstrated")
        self.assertEqual(Lifecycle(serious_ecological_risk=False).pregrant(), "not_applicable")

    def stopped(self):
        m = HostileControl()
        self.assertTrue(m.authorize())
        m.observe(harmful="running")
        m.confirmed_crossing()
        return m

    def test_ecological_only_floor_protective_minimum(self):
        m = self.stopped()
        m.assess_minimum(people_floor_risk=False, living_system_floor_risk=True,
                         lawful=True, independent=True, actual_capacity=True)
        self.assertEqual(m.escalation, "activate_prearranged_controller")
        self.assertEqual(m.required, "stop")
        self.assertFalse(m.safe_transition_demonstrated)

    def test_ecological_exception_does_not_allow_boundary_crossing(self):
        m = self.stopped()
        m.assess_minimum(people_floor_risk=False, living_system_floor_risk=True,
                         lawful=True, independent=True, actual_capacity=True,
                         prohibited_crossing=True)
        self.assertEqual(m.escalation, "unresolved_floor_risk")
        self.assertEqual(m.required, "stop")

    def test_old_harmful_operation_is_not_protective_minimum(self):
        m = self.stopped()
        m.assess_minimum(people_floor_risk=False, living_system_floor_risk=True,
                         lawful=True, independent=True, actual_capacity=True,
                         separate_protective_function=False)
        self.assertEqual(m.escalation, "unresolved_floor_risk")

    def test_total_failure_report_cannot_award_a_new_power(self):
        m = self.stopped()
        m.refusal(established_bypass=True, no_working_path=True)
        m.assess_minimum(people_floor_risk=False, living_system_floor_risk=True,
                         lawful=False, independent=False, actual_capacity=False)
        self.assertEqual((m.grant, m.actual, m.escalation),
                         ("ended", "running", "unresolved_floor_risk"))
        self.assertFalse(m.safe_transition_demonstrated)
        self.assertFalse(m.authorize())

    def test_verified_actual_minimum_and_cessation_separate(self):
        m = self.stopped()
        m.observe(harmful="continuing_downstream", minimum="verified_independent_safe_minimum")
        self.assertFalse(m.safe_transition_demonstrated)
        m.observe(harmful="ceased", minimum="unknown")
        self.assertFalse(m.safe_transition_demonstrated)
        m.observe(harmful="ceased", minimum="verified_independent_safe_minimum")
        self.assertTrue(m.safe_transition_demonstrated)

    def test_actual_failure_and_disposal_prompts_preserved(self):
        for name in ("01-Registration.md", "05-Power-Evaluation.md", "bundle-core.md", "review-core.md"):
            with self.subTest(name=name):
                txt = (ROOT / "02-Forms" / name).read_text().lower()
                for term in ("safe handling and disposal", "living system", "lawful", "actual", "refusal"):
                    self.assertIn(term, txt)
        trigger = (ROOT / "02-Forms" / "06-Stop-Trigger.md").read_text()
        self.assertIn("outstanding risk", trigger)
        self.assertIn("Required consequence", trigger)


if __name__ == "__main__":
    unittest.main()
