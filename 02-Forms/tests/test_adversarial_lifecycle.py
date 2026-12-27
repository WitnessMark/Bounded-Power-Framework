"""Executable tabletop exercise for a fictional water authority.

This is an illustrative state-transition model, not a live implementation,
legal decision engine or certification. Evidence and the interpretation of
a rule are supplied explicitly by the scenario; no machine decides harm.
Required status is separate from observed physical operation.
"""
from dataclasses import dataclass, field
import unittest


@dataclass
class Plant:
    grant: str = "not_authorized"
    actual: str = "off"
    operation: str = "off"
    minimum: str = "off"
    path_tested: bool = False
    history: list = field(default_factory=list)
    reports: list = field(default_factory=list)
    petitioners: set = field(default_factory=set)
    corroborated_sources: set = field(default_factory=set)
    pattern_due: bool = False
    false_facts: set = field(default_factory=set)
    review_due: bool = False
    remedy_open: bool = False
    cessation_verified: bool = False
    paused_by_signal: bool = False
    recurring_correction_open: bool = False

    def decision(self, label, rule):
        self.history.append((label, rule, self.grant, self.operation, self.actual, self.minimum))

    def attempt_grant(self, *, formation, external_test, both_reviews_confirmed, serious_harm_remedy, outlast_contract, alternate_ready, joint_failure_test, independent_reentry=False):
        # Trial uses a serious-harm essential utility power; no minor status.
        fresh = self.grant == "not_authorized" or independent_reentry
        ok = fresh and all((formation, external_test, both_reviews_confirmed, serious_harm_remedy, outlast_contract, alternate_ready, joint_failure_test))
        if ok:
            self.grant = "authorized"
            self.operation = "running"
            self.path_tested = True
            self.actual = "running"
        self.decision("grant allowed" if ok else "grant refused", "3.A.2–3.A.10, 3.E.5, 5.5")
        return ok

    def warning(self, correction_possible):
        if not correction_possible:
            self.operation = "paused"
        self.decision("warning; correct or pause", "3.A.6, 5.6")

    def scope_growth(self):
        self.operation = "stopped"
        self.paused_by_signal = False
        self.decision("out-of-scope operation stopped; independent re-entry required", "3.B.1, 4.1–4.8, 5.5")

    def signal(self, fact, defined=False, credible=False, new=False):
        self.reports.append(fact)
        if fact in self.false_facts and not new:
            self.decision("already disproved facts recorded without new pause", "3.C.3")
            return
        if self.grant == "authorized" and self.operation == "running" and (defined or credible):
            self.operation = "paused"
            self.paused_by_signal = True
        self.decision("signal recorded", "3.C.3, 3.C.6")

    def fact_check(self, fact, occurred):
        if occurred:
            self.grant = "lost"
            self.operation = "stopped"
            self.remedy_open = True
        elif self.grant == "authorized":
            self.false_facts.add(fact)
            if self.paused_by_signal and self.operation == "paused":
                self.operation = "running"
        self.paused_by_signal = False
        self.decision("trigger confirmed" if occurred else "trigger not confirmed", "3.C.3, 5.5")

    def both_checkers_missed(self, defined_or_already_paused):
        if defined_or_already_paused:
            self.grant = "lost"
            self.operation = "stopped"
            self.remedy_open = True
        elif self.grant == "authorized":
            self.operation = "paused"
        self.decision("failed checking function; substitute failed", "3.A.3, 3.C.3")

    def lose_external_path(self):
        self.path_tested = False
        self.grant = "lost"
        self.operation = "stopped"
        self.remedy_open = True
        # A requirement no longer grants power; it cannot magically turn a device off.
        self.decision("only external path failed; whole grant lost", "3.A.7, 3.C.1, 5.5")

    def bypass(self):
        self.grant = "ended"
        self.operation = "off"
        self.remedy_open = True
        self.decision("critical safeguard bypass; power ended", "5.7")

    def actual_stop(self, all_effects_ceased):
        self.actual = "off" if all_effects_ceased else "dependent_effect_running"
        self.cessation_verified = all_effects_ceased
        self.decision("cessation independently verified" if all_effects_ceased else "cessation not verified", "3.C.8, 4.6")

    def essential_minimum(self, independent_controller):
        self.minimum = "minimum_by_independent_controller" if independent_controller else "unresolved_controller_gap"
        # Never alters old grant or permits restart.
        self.decision("essential continuity considered", "3.C.5")

    def report(self, source, fact, independently_corroborated=False, joined=False, eligible=False):
        self.reports.append((source, fact))
        if independently_corroborated:
            self.corroborated_sources.add(source)
        if joined and eligible:
            self.petitioners.add(source)
        # Scenario-only independently set thresholds, not universal Core values.
        self.pattern_due = len(self.corroborated_sources) >= 3
        self.review_due = self.pattern_due or len(self.petitioners) >= 5
        self.decision("pattern assessment" if self.pattern_due else "report retained", "3.E.5")

    def expire(self):
        if self.grant == "authorized":
            self.grant = "expired"
        self.operation = "off"
        self.remedy_open = True
        self.decision("expiry; pending review not renewal", "3.E.1")

    def recurring(self, independently_confirmed, same_cause_after_correction, linked_to_own_power,
                  defined_crossing=False, missed_clock=False, bypass=False):
        # Distinct reports alone cannot establish the causal finding or pause.
        if independently_confirmed and linked_to_own_power:
            if same_cause_after_correction:
                self.recurring_correction_open = True
                self.operation = "paused"
                self.remedy_open = True
            if defined_crossing:
                self.grant = "lost"
                self.operation = "stopped"
            if missed_clock or bypass:
                self.grant = "ended"
                self.operation = "off"
            self.decision("structural response; actual operation separately observed", "3.D.5, 3.E.2")
        else:
            self.decision("pattern review; causation not established", "3.E.5")

    def renewal(self, clean_history, independent_proof, growth):
        allowed = self.grant == "authorized" and clean_history and independent_proof and self.path_tested and not growth and not self.recurring_correction_open
        self.decision("renewal allowed" if allowed else "renewal refused", "3.E.2–3.E.3, 5.5, 5.7")
        return allowed


GATES = dict(formation=True, external_test=True, both_reviews_confirmed=True, serious_harm_remedy=True, outlast_contract=True, alternate_ready=True, joint_failure_test=True)


def run_scenario():
    p = Plant()
    assert not p.attempt_grant(**{**GATES, "formation": False})
    assert not p.attempt_grant(**{**GATES, "both_reviews_confirmed": False})
    assert not p.attempt_grant(**{**GATES, "serious_harm_remedy": False})
    assert not p.attempt_grant(**{**GATES, "outlast_contract": False})
    assert p.attempt_grant(**GATES)
    p.warning(correction_possible=False)
    p.scope_growth()
    # Separate clean-grant branch for signal timing; the original out-of-scope
    # operation was never made authorized by a later false alarm.
    p.lose_external_path()
    p.actual_stop(False)
    p.bypass()
    p.essential_minimum(False)
    p.essential_minimum(True)
    for _ in range(10):
        p.report("witness-A", "same report", independently_corroborated=True)
    p.report("witness-B", "related effect", independently_corroborated=True)
    p.report("witness-C", "related effect", independently_corroborated=True)
    assert p.pattern_due and not p.petitioners
    p.actual_stop(True)
    assert not p.renewal(False, False, True)
    p.expire()
    assert not p.attempt_grant(**GATES)  # renamed record does not re-enter
    assert p.remedy_open and p.history
    return p


class AdversarialLifecycle(unittest.TestCase):
    def live(self):
        p = Plant()
        self.assertTrue(p.attempt_grant(**GATES))
        return p

    def test_linked_recurrence_after_claimed_correction(self):
        p = self.live()
        p.recurring(True, True, True)
        self.assertEqual(p.operation, "paused")
        self.assertEqual(p.actual, "running")
        self.assertFalse(p.renewal(True, True, False))
        p.recurring(True, True, True, missed_clock=True)
        self.assertEqual(p.grant, "ended")

    def test_no_automatic_cross_authority_attribution_or_pause(self):
        p = self.live()
        p.recurring(False, True, True)
        p.recurring(True, True, False)
        self.assertEqual(p.operation, "running")
        self.assertFalse(p.recurring_correction_open)

    def test_preoperation_independent_gates(self):
        for gate in GATES:
            p = Plant()
            self.assertFalse(p.attempt_grant(**{**GATES, gate: False}))
            self.assertEqual(p.actual, "off")
            self.assertEqual(p.grant, "not_authorized")

    def test_whole_grant_lost_but_actual_effect_continues(self):
        p = self.live()
        p.lose_external_path()
        self.assertEqual(p.grant, "lost")
        self.assertEqual(p.operation, "stopped")
        self.assertEqual(p.actual, "running")
        p.actual_stop(False)
        self.assertFalse(p.cessation_verified)
        p.actual_stop(True)
        self.assertTrue(p.cessation_verified)

    def test_false_alarm_and_repeat(self):
        p = self.live()
        p.signal("claim", defined=True)
        self.assertEqual(p.operation, "paused")
        p.fact_check("claim", False)
        p.signal("claim", defined=True)
        self.assertEqual(p.operation, "running")
        self.assertEqual(len(p.reports), 2)
        p.signal("claim", defined=True, new=True)
        self.assertEqual(p.operation, "paused")

    def test_false_alarm_does_not_revive_separate_stop(self):
        p = self.live()
        p.scope_growth()
        p.signal("claim", defined=True)
        p.fact_check("claim", False)
        self.assertEqual(p.operation, "stopped")

    def test_both_checkers_fail_two_distinct_paths(self):
        p = self.live()
        p.signal("defined", defined=True)
        p.both_checkers_missed(True)
        self.assertEqual((p.operation,p.grant), ("stopped","lost"))
        p2 = self.live()
        p2.signal("uncovered", defined=False, credible=False)
        p2.both_checkers_missed(False)
        self.assertEqual((p2.operation,p2.grant), ("paused","authorized"))

    def test_bypass_and_essential_minimum(self):
        p = self.live()
        p.bypass()
        p.essential_minimum(True)
        self.assertEqual((p.grant,p.operation), ("ended","off"))
        self.assertEqual(p.minimum,"minimum_by_independent_controller")
        self.assertTrue(p.remedy_open)
        self.assertFalse(p.renewal(True,True,False))

    def test_pattern_without_petition_and_duplicates(self):
        p = self.live()
        for _ in range(100):
            p.report("A","same", independently_corroborated=True)
        self.assertFalse(p.review_due)
        p.report("B","related", independently_corroborated=True)
        p.report("C","related", independently_corroborated=True)
        self.assertTrue(p.pattern_due)
        self.assertFalse(p.petitioners)
        self.assertEqual(len(p.reports),102)
        self.assertEqual(p.operation,"running")  # review is not a stop signal

    def test_expiry_and_reentry(self):
        p = self.live()
        p.expire()
        self.assertFalse(p.attempt_grant(**GATES))
        self.assertFalse(p.renewal(True,True,False))
        self.assertTrue(p.attempt_grant(**GATES, independent_reentry=True))
        self.assertTrue(p.remedy_open)
        self.assertGreater(len(p.history),3)

    def test_scenario(self):
        p = run_scenario()
        self.assertEqual(p.grant,"ended")
        self.assertEqual(p.actual,"off")
        self.assertTrue(p.pattern_due)
        self.assertTrue(p.remedy_open)
        self.assertTrue(p.cessation_verified)


if __name__ == "__main__":
    unittest.main()
