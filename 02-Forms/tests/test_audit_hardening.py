"""Regression tests for implementation audit findings; fictional data only."""
import re
import sys
import unittest
from pathlib import Path
from datetime import date

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import validate_record as v


def fixture(name):
    return (HERE / (name + ".md")).read_text()


def add_current_schedules(text):
    form = (HERE.parent / "05-Power-Evaluation.md").read_text()
    for lab, following in (("B4a","B5"), ("B6a","B7"), ("B9a","B10")):
        block = re.search(r"\*\*"+lab+r"\..*?(?=\*\*"+following+r"\.)", form, re.S).group()
        lines = block.splitlines()
        schedule = lines[0] + "\n\n" + "\n".join(line for line in lines if line.startswith("|") or line.startswith(("- Pattern finding", "- Actual response"))) + "\n\n"
        text = text.replace("**"+following+".", schedule+"**"+following+".", 1)
    return text


class AuditHardening(unittest.TestCase):
    def setUp(self):
        self.vocab = v.load_vocab(HERE.parent / "VOCAB.yml")
        self.card = fixture("TEST-GOOD-PUBLIC-V1-0-1-CARD")
        self.packet = fixture("TEST-GOOD-PUBLIC-V1-PACKET-FOUR-EVALUATIONS")
        self.statement = fixture("TEST-GOOD-STATEMENT")
        self.trigger = fixture("TEST-GOOD-STOP-TRIGGER")
        self.reg = fixture("TEST-GOOD-CHECKS-SOURCE-CHECKED")

    def check(self, text, peers=()):
        entries = [("TEST-audit.md", text)] + list(peers)
        return v.validate_one(entries[0][0], text, self.vocab, v.build_index(entries))

    def assert_error(self, text, expected, peers=()):
        result = self.check(text, peers)
        self.assertTrue(any(expected in e for e in result.errors), result.errors)

    def checked_card(self):
        return (self.card.replace("status: draft", "status: source_checked")
                .replace("person_check: NONE", "person_check: {date: 2026-12-26}")
                .replace("Draft, not for publication. Its sources have not yet been checked against what it says.",
                         "A person checked every specific fact against its cited source on 2026-12-26."))

    def test_duplicate_source(self):
        text = self.checked_card().replace("| unverified |", "| unverified |\n| S1 | first_hand | Other fictional observation | NONE | Test fixture | | yes |")
        self.assert_error(text, "duplicate source ID")

    def test_blank_verification(self):
        self.assert_error(self.checked_card().replace("| unverified |", "| |"), "still unverified")

    def test_duplicate_yaml(self):
        self.assert_error(self.card.replace("  status: draft", "  status: source_checked\n  status: draft"), "duplicate YAML key")

    def test_withheld_coordinates(self):
        for axis in ("latitude", "longitude"):
            with self.subTest(axis=axis):
                text = self.statement.replace(axis + ": UNKNOWN", axis + ": 12.34").replace("precision: locality", "precision: withheld")
                self.assert_error(text, "precision is withheld")

    def test_unknown_edition(self):
        text = self.reg.replace("name: registration, version: v1, date: 2026-11-05",
                                "name: registration, version: v1.0.1, date: 2026-12-27")
        self.assert_error(text, "unrecognized form edition")

    def test_invalid_date(self):
        self.assert_error(self.card.replace("prepared_date: '2026-12-22'", "prepared_date: '2026-99-99'"), "prepared_date")

    def test_wrong_metadata_shape(self):
        self.assert_error(re.sub(r"institution:\n.*?(?=classification:)", "institution: [fictional]\n", self.card, flags=re.S), "malformed")

    def test_status_claim(self):
        self.assert_error(self.card.replace("against what it says.", "against what it says. All requirements are independently certified conforming."), "fixed wording")

    def test_table_mutations(self):
        entries = v.unpack_packet(self.packet)
        name, text = entries[1]
        for bad, message in [
            (text.replace("| Authorization | Core requirements | UNKNOWN | compliance not demonstrated |", "| Authorization |"), "needs all four columns"),
            (text.replace("| Cognitive integrity | UNKNOWN | UNKNOWN | |", "| Cognitive integrity unrelated placeholder |"), "exactly one B6 row for Cognitive integrity"),
            (text.replace("| Cognitive integrity | UNKNOWN | UNKNOWN | |", "| Cognitive integrity | UNKNOWN | yes | |"), "yes/no needs a source"),
            (text.replace("| Cognitive integrity | UNKNOWN | UNKNOWN | |", "| Cognitive integrity | UNKNOWN | not_applicable | |"), "not_applicable needs a reason"),
        ]:
            with self.subTest(message=message):
                self.assert_error(bad, message, entries[:1])

    def test_witness_link_alias_review(self):
        text = self.statement.replace("record_id: NONE", "record_id: SCBP-REG-NNNN-FICTIONAL-TEST").replace("power_id: UNKNOWN", "power_id: P1")
        result = self.check(text, [("TEST-card.md", self.card)])
        self.assertFalse(result.errors, result.errors)
        self.assertTrue(any("institution name differs" in x for x in result.reviews))

    def test_operative_nonadopter(self):
        text = self.trigger.replace("mode: diagnostic", "mode: operative")
        self.assert_error(text, "contradicts linked non-adopted", [("TEST-card.md", self.card.replace("adoption_status: UNKNOWN", "adoption_status: not_adopted"))])

    def test_empty_trigger_section(self):
        text = self.trigger.replace("UNKNOWN.\n\n### C.", "\n### C.")
        self.assert_error(text, "section empty", [("TEST-card.md", self.card)])

    def test_structured_trigger_required(self):
        text = self.trigger.replace("trigger_id:", "trigger_form: {version: v1.0.2, date: 2026-12-26}\ntrigger_id:")
        self.assert_error(text, "needs one nonempty Institution and operation field", [("TEST-card.md", self.card)])

    def auth(self):
        name, text = v.unpack_packet(self.packet)[1]
        # Synthetic, adopting draft; complete unknowns are permitted but grant no authority.
        text = text.replace("name: power_evaluation", "name: registration").replace("version: v1\n  date: '2026-12-23'", "version: v1.0.2\n  date: '2026-12-26'")
        text = text.replace("record_type: observed", "record_type: authorization\nauthorization_status: draft").replace("adoption_status: UNKNOWN", "adoption_status: adopted")
        text = text.replace("SCBP-REG-NNNN-FICTIONAL-TEST-P1-E1", "SCBP-REG-NNNN-FICTIONAL-TEST-AUTH")
        text = re.sub(r"^card_ref:.*\n", "", text, flags=re.M)
        text = text.replace("## Power P1", "## PART A — Institution\nFictional test office [S1].\n\n## Power P1")
        text += "\n## PART E — Authorization records only\n\n### Authorization P1\n\n" + "\n".join("- " + x + ": UNKNOWN" for x in v.AUTH_FIELDS) + "\n"
        return add_current_schedules(text)

    def test_complete_authorization_draft(self):
        result = self.check(self.auth())
        self.assertFalse(result.errors, result.errors)

    def test_documented_authorization_not_just_draft(self):
        text = self.auth().replace("authorization_status: draft", "authorization_status: documented")
        self.assert_error(text, "documented authorization requires prepared_by")
        self.assert_error(text.replace("prepared_by: person", "prepared_by: authority"), "cannot leave")

    def test_incomplete_authorization(self):
        text = self.auth()
        self.assert_error(text.replace("adoption_status: adopted", "adoption_status: not_adopted"), "requires adoption_status")
        self.assert_error(re.sub(r"^\| Authorization \|.*\n", "", text, flags=re.M), "ten B4 rows")
        self.assert_error(text.replace("- Term and decision: UNKNOWN", "- Term and decision:"), "Term and decision field")
        self.assert_error(text.split("### Authorization P1")[0], "nonempty PART E")

if __name__ == "__main__":
    unittest.main()
