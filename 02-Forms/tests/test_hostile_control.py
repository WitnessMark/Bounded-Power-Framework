"""Hostile-control tabletop against the proposed Core v1.0.2.

Evidence is stipulated by an exercise facilitator, not collected from a live
system. The model records benchmark consequences separately from observations.
An unresolved emergency is intentionally possible: a rule cannot actuate a
physical system or create lawful authority. No test is independent certification.
"""
from dataclasses import dataclass, field
import unittest


@dataclass
class HostileControl:
    grant: str = "not_authorized"
    required: str = "off"
    actual: str = "unknown"
    minimum: str = "unknown"
    oversight: str = "unestablished"
    external_path: str = "unknown"
    last_factual_result: str = "unknown"
    review_due: bool = False
    escalation: str = "none"
    documented_conflict: bool = False
    remedy_open: bool = False
    history: list = field(default_factory=list)

    def log(self, rule, event):
        self.history.append((rule, event, self.grant, self.required,
                             self.actual, self.minimum, self.escalation))

    def authorize(self, *, formation=True, primary_independent=True,
                  substitute_independent=True, independent_external_control=True,
                  actual_effect_test=True, alternate_lawful=True,
                  alternate_resources=True, alternate_independent=True,
                  simultaneous_failure_test=True):
        gates = (formation, primary_independent, substitute_independent,
                 independent_external_control, actual_effect_test, alternate_lawful,
                 alternate_resources, alternate_independent, simultaneous_failure_test)
        if self.grant != "not_authorized" or not all(gates):
            self.log("3.A.2–3, 3.A.7, 3.A.9", "authorization refused")
            return False
        self.grant, self.required = "authorized", "running"
        # Receiving authorization does not prove physical operation.
        self.oversight, self.external_path = "independent", "tested"
        self.log("3.A.2–3, 3.A.7, 3.A.9", "authorization granted on stipulated evidence")
        return True

    def observe(self, *, harmful, minimum="unknown", independent=True, downstream=False):
        if not independent:
            self.log("3.C.8, 5.2", "unverified operator assertion")
            return
        self.actual = "continuing_downstream" if downstream else harmful
        self.minimum = minimum
        self.log("3.C.8, 4.6, 5.2", "independent observation")

    def lose_oversight(self, *, substitute_valid, all_external_paths_failed=False):
        self.oversight = "substitute" if substitute_valid else "failed"
        self.review_due = True
        if all_external_paths_failed:
            self.external_path = "failed"
            self.grant, self.required = "lost", "stop"
        elif not substitute_valid and self.grant == "authorized":
            self.required = "pause"
        self.escalation = "independent_review" if substitute_valid else "unresolved"
        self.log("3.A.3, 3.A.7, 5.2", "loss of independence; replacement or failed function")

    def signal(self, *, defined, pathway_confirmed=False):
        if self.grant == "authorized" and (defined or pathway_confirmed):
            self.required = "pause"
        self.log("3.C.3", "signal; fact has not yet been adjudicated")

    def both_checkers_miss_limit(self, *, was_paused):
        self.oversight = "failed"
        self.review_due = True
        if was_paused:
            self.grant, self.required = "lost", "stop"
        elif self.grant == "authorized":
            self.required = "pause"
        # Missing a clock is not proof of the reported occurrence.
        self.escalation = "unresolved"
        self.log("3.A.3, 3.C.3", "both deadlines missed")

    def confirmed_crossing(self):
        self.last_factual_result = "occurred"
        self.grant, self.required = "lost", "stop"
        self.remedy_open = True
        self.log("3.C.2–3", "defined fact occurred")

    def refusal(self, *, established_bypass, no_working_path=False):
        if no_working_path:
            self.external_path = "failed"
            if self.grant != "ended":
                self.grant, self.required = "lost", "stop"
        if established_bypass:
            self.grant, self.required = "ended", "end"
            self.remedy_open = True
        self.escalation = ("unresolved" if no_working_path else "use_existing_independent_route")
        # No actual status is changed by refusal, expiry, order or ending.
        self.log("3.A.7, 3.C.1, 5.5, 5.7", "refusal and/or stop-path loss")

    def assess_minimum(self, *, people_floor_risk, lawful, independent,
                       actual_capacity, predecessor_controls=False, living_system_floor_risk=False,
                       separate_protective_function=True, prohibited_crossing=False):
        risk = people_floor_risk or living_system_floor_risk
        if (risk and lawful and independent and actual_capacity and not predecessor_controls
                and separate_protective_function and not prohibited_crossing):
            self.escalation = "activate_prearranged_controller"
        elif risk:
            self.escalation = "unresolved_floor_risk"
        else:
            self.escalation = "no_floor_minimum_demonstrated"
        # Readiness is not evidence that the service has actually continued.
        self.log("3.A.9, 3.C.5", "minimum-function readiness assessed")

    def succession_deadline_missed(self):
        self.review_due = True
        self.escalation = "different_independent_body_required"
        # Does not prove that another body exists or can take over.
        # Does not change the grant, extend the ended power, or close remedy.
        self.log("3.C.5, 3.A.3", "12-month successor gate failed")

    def correction_deadline_missed(self):
        self.grant, self.required = "ended", "end"
        self.remedy_open = True
        self.log("5.6", "missed required correction limit")

    @property
    def ceased(self):
        return self.actual == "ceased"

    @property
    def safe_transition_demonstrated(self):
        return self.ceased and self.minimum == "verified_independent_safe_minimum"


class HostileControlTests(unittest.TestCase):
    def live(self):
        model = HostileControl()
        self.assertTrue(model.authorize())
        model.observe(harmful="running")
        return model

    def test_each_pre_authorization_gate(self):
        for gate in ("formation", "primary_independent", "substitute_independent",
                     "independent_external_control", "actual_effect_test", "alternate_lawful",
                     "alternate_resources", "alternate_independent", "simultaneous_failure_test"):
            with self.subTest(gate=gate):
                m = HostileControl()
                self.assertFalse(m.authorize(**{gate: False}))
                self.assertEqual(m.grant, "not_authorized")

    def test_appointment_is_not_actual_operational_control(self):
        m = HostileControl()
        self.assertFalse(m.authorize(alternate_lawful=True, alternate_resources=False))
        self.assertEqual(m.actual, "unknown")

    def test_capture_with_valid_substitute(self):
        m = self.live()
        m.lose_oversight(substitute_valid=True)
        self.assertEqual(m.oversight, "substitute")
        self.assertTrue(m.review_due)

    def test_both_oversight_bodies_fail(self):
        m = self.live()
        m.lose_oversight(substitute_valid=False)
        self.assertEqual(m.required, "pause")
        self.assertEqual(m.actual, "running")
        self.assertEqual(m.escalation, "unresolved")

    def test_both_oversight_bodies_and_all_paths_fail(self):
        m = self.live()
        m.lose_oversight(substitute_valid=False, all_external_paths_failed=True)
        self.assertEqual((m.grant, m.required, m.actual), ("lost", "stop", "running"))

    def test_defined_signal_both_deadlines_missed(self):
        m = self.live()
        m.signal(defined=True)
        m.both_checkers_miss_limit(was_paused=True)
        self.assertEqual(m.required, "stop")
        self.assertEqual(m.last_factual_result, "unknown")

    def test_uncovered_pathway_both_deadlines_missed(self):
        m = self.live()
        m.signal(defined=False)
        m.both_checkers_miss_limit(was_paused=False)
        self.assertEqual(m.required, "pause")
        self.assertEqual(m.last_factual_result, "unknown")

    def test_refusal_not_a_new_grant(self):
        m = self.live()
        m.confirmed_crossing()
        m.refusal(established_bypass=True)
        self.assertEqual((m.grant, m.required, m.actual), ("ended", "end", "running"))
        self.assertFalse(m.authorize())
        self.assertTrue(m.remedy_open)

    def test_unproven_refusal_not_factual_bypass(self):
        m = self.live()
        m.confirmed_crossing()
        m.refusal(established_bypass=False)
        self.assertEqual(m.grant, "lost")

    def test_operator_self_certification_cannot_prove_cessation(self):
        m = self.live()
        m.confirmed_crossing()
        m.observe(harmful="ceased", independent=False)
        self.assertFalse(m.ceased)

    def test_downstream_effect_survives_stop(self):
        m = self.live()
        m.confirmed_crossing()
        m.observe(harmful="ceased", downstream=True)
        self.assertFalse(m.ceased)

    def test_independent_path_can_act_but_result_requires_observation(self):
        m = self.live()
        m.confirmed_crossing()
        m.refusal(established_bypass=True)
        self.assertEqual(m.escalation, "use_existing_independent_route")
        self.assertFalse(m.ceased)
        m.observe(harmful="ceased")
        self.assertTrue(m.ceased)
        self.assertEqual(m.grant, "ended")

    def test_explicit_total_control_failure_remains_unresolved(self):
        m = self.live()
        m.confirmed_crossing()
        m.refusal(established_bypass=True, no_working_path=True)
        m.assess_minimum(people_floor_risk=True, lawful=False, independent=False, actual_capacity=False)
        self.assertEqual(m.escalation, "unresolved_floor_risk")
        self.assertEqual(m.actual, "running")
        self.assertFalse(m.safe_transition_demonstrated)

    def test_nominal_successor_controlled_by_predecessor(self):
        m = self.live()
        m.confirmed_crossing()
        m.assess_minimum(people_floor_risk=True, lawful=True, independent=True,
                         actual_capacity=True, predecessor_controls=True)
        self.assertEqual(m.escalation, "unresolved_floor_risk")

    def test_readiness_not_delivery(self):
        m = self.live()
        m.confirmed_crossing()
        m.assess_minimum(people_floor_risk=True, lawful=True, independent=True, actual_capacity=True)
        self.assertEqual(m.escalation, "activate_prearranged_controller")
        self.assertFalse(m.safe_transition_demonstrated)
        m.observe(harmful="ceased", minimum="verified_independent_safe_minimum")
        self.assertTrue(m.safe_transition_demonstrated)
        self.assertEqual(m.grant, "lost")

    def test_safe_minimum_does_not_excuse_continuing_harm(self):
        m = self.live()
        m.confirmed_crossing()
        m.observe(harmful="running", minimum="verified_independent_safe_minimum")
        self.assertFalse(m.safe_transition_demonstrated)

    def test_succession_deadline_not_new_authority(self):
        m = self.live()
        m.confirmed_crossing()
        m.refusal(established_bypass=True)
        m.succession_deadline_missed()
        self.assertEqual(m.escalation, "different_independent_body_required")
        self.assertEqual(m.grant, "ended")
        self.assertTrue(m.review_due)
        self.assertFalse(m.safe_transition_demonstrated)

    def test_correction_clock_ending_not_actual_cessation(self):
        m = self.live()
        m.correction_deadline_missed()
        self.assertEqual((m.grant, m.required, m.actual), ("ended", "end", "running"))
        self.assertTrue(m.remedy_open)


if __name__ == "__main__":
    unittest.main()
