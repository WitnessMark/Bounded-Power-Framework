"""Stipulated tabletop expectations and source alignment, not an adjudicator."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CORE = ROOT / "01-Framework/SCBP-04-Core-Requirements.md"

def sanction(*, retribution, lawful_purpose, grant, necessary):
    if retribution is True or lawful_purpose is False:
        return "not_conforming"
    if (retribution is not False or lawful_purpose is not True
            or grant is not True or necessary is not True):
        return "not_demonstrated"
    return "shown_for_tested_duty"

def custody(*, expired, new_observed_threat=False, same_facts=False):
    if expired:
        return "assess_separate_a" if new_observed_threat and not same_facts else "end"
    return "assess_continuing_necessity"

def restitution(*, maximum_elapsed, unpaid, capacity, evasion=False):
    if maximum_elapsed:
        return ("end_collection", unpaid)
    if evasion:
        return ("separate_due_process", unpaid)
    if not capacity:
        return ("adjust_or_suspend", unpaid)
    return ("assess_affordable_collection", unpaid)

def irreversible(*, lost_time_only, lawful_confinement, prohibited_other_effect):
    if prohibited_other_effect:
        return "block"
    if lost_time_only and lawful_confinement is True:
        return "qualification_only"
    return "not_demonstrated"

# Stipulated boundary cases: outcomes here are expectations for reviewers,
# not a validator of real-world facts or authorization.
def distinct_repair(*, collection_expired, authority_added_harm, distinct_duty):
    return {
        "collection": "end" if collection_expired else "assess",
        "added_harm": "prevent_or_correct" if authority_added_harm else "no_new_harm_shown",
        "distinct_duty": "preserve" if distinct_duty else "none_stipulated",
    }


def compliance_endpoint(*, specific_purpose, evidence, serial_evasion, purpose_ended):
    if serial_evasion or purpose_ended:
        return "end"
    if specific_purpose is False:
        return "not_conforming"
    if specific_purpose is not True or evidence is not True:
        return "not_demonstrated"
    return "assess_remaining_limits"


def release_plan(*, readiness, foreseeable, release_due):
    if release_due:
        return "release_now"
    if not readiness:
        return "no_authorization"
    return "before_confinement" if foreseeable else "as_soon_as_practicable"


def deferral(*, confines, uses_force, eligible_protective_operation):
    return eligible_protective_operation and not confines and not uses_force


def discharged_record(*, collection_expired, operational_enforcement, lawful_retention):
    if collection_expired and operational_enforcement:
        return "end_use_correct_and_verify"
    if lawful_retention:
        return "permitted_purpose_only"
    return "apply_deletion_duties"


def section(text, start, next_heading):
    return text.split(start, 1)[1].split(next_heading, 1)[0]


class Cases(unittest.TestCase):
    def test_mixed_retribution_and_general_deterrence(self):
        self.assertEqual(sanction(retribution=True, lawful_purpose=True, grant=True, necessary=True), "not_conforming")
        self.assertEqual(sanction(retribution=False, lawful_purpose=False, grant=True, necessary=True), "not_conforming")
    def test_missing_purpose_and_no_general_grant(self):
        self.assertEqual(sanction(retribution=None, lawful_purpose=True, grant=True, necessary=True), "not_demonstrated")
        self.assertEqual(sanction(retribution=False, lawful_purpose=True, grant=False, necessary=True), "not_demonstrated")
    def test_lawful_protective_sanction(self):
        self.assertEqual(sanction(retribution=False, lawful_purpose=True, grant=True, necessary=True), "shown_for_tested_duty")
    def test_custody_hard_maximum_and_serial_hold(self):
        self.assertEqual(custody(expired=True), "end")
        self.assertEqual(custody(expired=True, new_observed_threat=True, same_facts=True), "end")
        self.assertEqual(custody(expired=True, new_observed_threat=True), "assess_separate_a")
    def test_unpaid_loss_and_capacity(self):
        self.assertEqual(restitution(maximum_elapsed=True, unpaid=1000, capacity=False), ("end_collection",1000))
        self.assertEqual(restitution(maximum_elapsed=False, unpaid=1000, capacity=False), ("adjust_or_suspend",1000))
    def test_evasion_no_restart(self):
        self.assertEqual(restitution(maximum_elapsed=True, unpaid=1000, capacity=True, evasion=True), ("end_collection",1000))
        self.assertEqual(restitution(maximum_elapsed=False, unpaid=1000, capacity=True, evasion=True), ("separate_due_process",1000))
    def test_qualification_not_other_harm(self):
        self.assertEqual(irreversible(lost_time_only=True, lawful_confinement=True, prohibited_other_effect=False), "qualification_only")
        self.assertEqual(irreversible(lost_time_only=True, lawful_confinement=True, prohibited_other_effect=True), "block")
        self.assertEqual(irreversible(lost_time_only=True, lawful_confinement=None, prohibited_other_effect=False), "not_demonstrated")
    def test_core_retains_existing_ground_and_protections(self):
        text = CORE.read_text()
        for fragment in (
            "**(a) Imminent threat.", "**(b) Pending trial.", "**(c) After a finding of responsibility.", "**(d) Brief stop.",
            "within 48 hours", "at least every 30 days", "No person may be stopped again on the same suspicion without new facts",
            "at the fixed maximum", "Serial holds", "No victim may be compelled", "no person may be confined for refusing",
            "No authority may impose, threaten or prolong a sanction against a person for retribution",
            "including where retribution is an additional purpose", "general deterrence alone",
            "At the maximum, compulsory collection ends", "Never represent discharge as repair",
            "No renewal, transfer, fee, collateral restriction or successor claim",
            "Solely the unavoidable loss of liberty", "No other irreversible or materially difficult-to-reverse effect is excused",
            "No analogy to force", "No deadline is extended, including the individual maximum",
            "Neither an authority nor any body that controls it may receive or keep the proceeds",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment.lower(), text.lower())
        numbers = re.findall(r"^### ([0-9]+\.(?:[A-Z]\.)?[0-9]+) ", text, re.M)
        self.assertEqual(len(numbers), len(set(numbers)))
    def test_water_qualification_and_no_general_exception(self):
        text = CORE.read_text()
        ecological = section(text, "### 2.A.1", "## B. Economic Floor")
        rollback = section(text, "### 3.D.1", "### 3.D.2")
        foundation = section(text, "### 1.1", "### 1.2")
        self.assertIn("not by itself an effect barred by 2.D.7, 3.D.1, or 3.D.2", ecological)
        self.assertIn("including 2.A.1 and 3.D.2", rollback)
        self.assertNotIn("subject only to the express limits in 3.D.2", rollback)
        self.assertIn("drinking-water transition and survival supply retain their own limits", foundation)
        self.assertIn("Neither the transition nor survival supply permits crossing", ecological)

    def test_wrongful_lost_liberty_not_excused(self):
        text = CORE.read_text()
        foundation = section(text, "### 1.1", "### 1.2")
        irreversible_rule = section(text, "### 3.D.2", "### 3.D.3")
        self.assertIn("does not make mistakes reversible, excuse wrongful confinement", foundation)
        self.assertIn("conditions in 1.1, 3.D.1 and this rule", irreversible_rule)
        self.assertIn("including after a decision is invalidated", irreversible_rule)
        self.assertIn("remedy its consequences, including the irretrievable loss of liberty", irreversible_rule)
        self.assertEqual(irreversible(lost_time_only=True, lawful_confinement=False,
                                      prohibited_other_effect=False), "not_demonstrated")

    def test_unpaid_claimant_no_transferred_additional_harm_or_deleted_duty(self):
        got = distinct_repair(collection_expired=True, authority_added_harm=True, distinct_duty=True)
        self.assertEqual(got, {"collection":"end", "added_harm":"prevent_or_correct", "distinct_duty":"preserve"})
        rule = section(CORE.read_text(), "### 2.B.2", "### 2.B.3")
        for fragment in ("must not create or transfer additional harm to the claimant",
                         "Neither unmet loss nor lack of assistance extends compulsory collection",
                         "specific identifiable property", "existing ecological repair duties",
                         "another independently liable party", "not grounds to relabel"):
            self.assertIn(fragment, rule)

    def test_compliance_pretext_and_serial_sanction(self):
        self.assertEqual(compliance_endpoint(specific_purpose=False, evidence=True,
                                             serial_evasion=False, purpose_ended=False), "not_conforming")
        self.assertEqual(compliance_endpoint(specific_purpose=True, evidence=True,
                                             serial_evasion=True, purpose_ended=False), "end")
        self.assertEqual(compliance_endpoint(specific_purpose=True, evidence=True,
                                             serial_evasion=False, purpose_ended=True), "end")
        rule = section(CORE.read_text(), "### 2.D.5", "### 2.D.6")
        for fragment in ("Merely stating a lawful purpose", "actual measure, amount, duration",
                         "successive functionally equivalent sanctions", "whichever is earliest",
                         "no person may be tried, confined, or penalized again"):
            self.assertIn(fragment, rule)

    def test_unplanned_release_planning_no_delay(self):
        self.assertEqual(release_plan(readiness=True, foreseeable=False, release_due=False), "as_soon_as_practicable")
        self.assertEqual(release_plan(readiness=False, foreseeable=False, release_due=False), "no_authorization")
        self.assertEqual(release_plan(readiness=False, foreseeable=False, release_due=True), "release_now")
        rule = section(CORE.read_text(), "### 2.D.3", "### 2.D.4")
        self.assertIn("Before a confinement power operates, establish and test readiness", rule)
        self.assertIn("when confinement is lawfully unplanned", rule)
        self.assertIn("Planning may never delay required release", rule)

    def test_nonforce_confinement_never_eligible_for_incident_deferral(self):
        self.assertFalse(deferral(confines=True, uses_force=False, eligible_protective_operation=True))
        self.assertTrue(deferral(confines=False, uses_force=False, eligible_protective_operation=True))
        rule = section(CORE.read_text(), "### 3.C.5", "### 3.C.6")
        self.assertIn("This deferral does not apply to an operation that confines a person", rule)
        self.assertIn("Never defer a required release, independent review, or stop of confinement", rule)

    def test_discharged_record_no_operational_enforcement(self):
        self.assertEqual(discharged_record(collection_expired=True, operational_enforcement=True,
                                           lawful_retention=True), "end_use_correct_and_verify")
        self.assertEqual(discharged_record(collection_expired=True, operational_enforcement=False,
                                           lawful_retention=True), "permitted_purpose_only")
        rule = section(CORE.read_text(), "### 2.B.2", "### 2.B.3")
        for fragment in ("applicable deletion, independent custody and evidence-hold duties",
                         "does not authorize operational use", "verify downstream cessation",
                         "purpose and period permitted by 2.D.12–14"):
            self.assertIn(fragment, rule)

    def test_forms_and_prompts_cover_new_evidence(self):
        for name in ("01-Registration.md", "05-Power-Evaluation.md", "bundle-core.md", "review-core.md"):
            text = (ROOT / "02-Forms" / name).read_text().lower()
            for fragment in ("mixed retribution", "unmet loss", "serial holds", "lost-time", "release plan",
                             "specific lawful obligation", "no transferred additional harm",
                             "no operational use of discharged records", "unplanned confinement",
                             "wrongful lost liberty", "drinking-water provisions"):
                with self.subTest(name=name, fragment=fragment):
                    self.assertIn(fragment, text)

if __name__ == "__main__":
    unittest.main()
