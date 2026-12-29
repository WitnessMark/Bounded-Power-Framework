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
            "Solely the unavoidable passage of time", "neither excuses any other irreversible",
            "No analogy to force", "No deadline is extended, including the individual maximum",
            "Neither an authority nor any body that controls it may receive or keep the proceeds",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment.lower(), text.lower())
        numbers = re.findall(r"^### ([0-9]+\.(?:[A-Z]\.)?[0-9]+) ", text, re.M)
        self.assertEqual(len(numbers), len(set(numbers)))
    def test_forms_and_prompts_cover_new_evidence(self):
        for name in ("01-Registration.md", "05-Power-Evaluation.md", "bundle-core.md", "review-core.md"):
            text = (ROOT / "02-Forms" / name).read_text().lower()
            for fragment in ("mixed retribution", "unmet loss", "serial holds", "lost-time", "release plan"):
                with self.subTest(name=name, fragment=fragment):
                    self.assertIn(fragment, text)

if __name__ == "__main__":
    unittest.main()
