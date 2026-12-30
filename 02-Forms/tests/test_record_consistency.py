"""Contradictions within and between records; fictional data only."""
import re
import unittest
import test_audit_hardening as h

v = h.v


class RecordConsistency(unittest.TestCase):
    def setUp(self):
        self.base = h.AuditHardening("test_duplicate_source")
        self.base.setUp()
        self.auth = self.base.auth()

    def errors(self, text, peers=()):
        return self.base.check(text, peers).errors

    def row(self, text, floor, answer):
        return re.sub(rf"(?m)^\| {floor} \|.*$", f"| {floor} | Is the Floor met? | {answer} | [S1] |", text, count=1)

    def floors(self, text, finding):
        text = re.sub(r"(?m)^(\s+floors:) .*$", rf"\1 {finding}", text, count=1)
        return re.sub(r"(?m)^\| Floors \|.*$", f"| Floors | Core requirements | B6 [S1] | {finding.replace('_', ' ')} |", text, count=1)

    def ecology_met(self, text):
        text = re.sub(r"(?m)^(\| E1 \| [^|]+ \|).*$", r"\1 observed [S1] | conforming | [S1] |", text)
        return self.row(text, "Ecological", "yes")

    def test_honest_unknown(self):
        self.assertFalse(self.errors(self.auth))

    def test_failed_floor_drives_finding(self):
        failed = self.row(self.auth, "Economic", "no, the Floor is not met")
        self.assertTrue(any("must be not_conforming" in e for e in self.errors(failed)))
        self.assertFalse(self.errors(self.floors(failed, "not_conforming")))

    def test_bare_or_doubtful_answer_left_to_a_person(self):
        for answer in ("no", "yes", "UNKNOWN whether the Floor is not met", "no; nothing shows that the Floor is not met"):
            self.assertFalse(self.errors(self.row(self.auth, "Economic", answer)), answer)

    def test_unknown_floor_cannot_conform(self):
        text = self.floors(self.ecology_met(self.auth), "conforming")
        self.assertTrue(any("Economic is UNKNOWN" in e for e in self.errors(text)))
        for floor in v.FLOOR_LABELS[1:]:
            text = self.row(text, floor, "yes, the Floor is met")
        self.assertFalse(self.errors(text))

    def test_source_tag_does_not_make_unknown_evidence(self):
        cells = "| bodily | UNKNOWN | UNKNOWN | UNKNOWN | unknown | UNKNOWN |"
        self.assertIn(cells, self.auth)
        low = self.auth.replace(cells, "| bodily | UNKNOWN [S1] | minor [S1] | none [S1] | low | panel finding [S1] |")
        self.assertTrue(any("low harm cannot rest" in e for e in self.errors(low)))
        self.assertFalse(self.errors(low.replace("UNKNOWN [S1] | minor", "a late notice, extent of delay not UNKNOWN [S1] | minor")))
        row = "| E1 | Own contribution | UNKNOWN | not_demonstrated | UNKNOWN |"
        self.assertIn(row, self.auth)
        eco = self.auth.replace(row, "| E1 | Own contribution | UNKNOWN [S1] | conforming | [S1] |")
        self.assertTrue(any("unknown evidence cannot support" in e for e in self.errors(eco)))

    def trigger(self, **fields):
        form = (h.HERE.parent / "06-Stop-Trigger.md").read_text()
        meta = re.search(r"```yaml\n(.*?)```", form, re.S).group(1).replace("YYYY-MM-DD", "2026-12-28")
        for key, value in fields.items():
            meta = re.sub(rf"(?m)^{key}:.*$", f"{key}: {value}", meta)
        return "---\n" + meta + "---\n# Fictional trigger\n\n" + form[form.index("### A. Condition"):]

    def test_pause_and_check(self):
        reported = dict(basis="defined_condition", signal_kind="reported_defined_condition")
        pathway = dict(basis="credible_pathway", signal_kind="uncovered_pathway")
        self.assertFalse(self.errors(self.trigger(**reported, check_result="pending", benchmark_consequence="pause")))
        # Both checking bodies missed their limits: a pause becomes a stop (3.C.3).
        self.assertFalse(self.errors(self.trigger(**reported, check_result="pending", benchmark_consequence="stop")))
        self.assertFalse(self.errors(self.trigger(**reported, check_result="not_occurred", benchmark_consequence="pause_ended")))
        self.assertTrue(self.errors(self.trigger(**reported, check_result="pending", benchmark_consequence="pause_ended")))
        self.assertTrue(self.errors(self.trigger(**pathway, check_result="occurred", benchmark_consequence="pause_ended")))
        late = self.base.check(self.trigger(**reported, check_result="not_occurred", benchmark_consequence="stop"))
        self.assertFalse(late.errors)
        self.assertTrue(any("did not occur" in x for x in late.reviews))

    def test_duplicate_ids(self):
        statement = h.fixture("TEST-GOOD-STATEMENT")
        response = h.fixture("TEST-GOOD-RESPONSE-CHANGE-NOTICE")
        trigger = self.trigger(trigger_id="SCBP-ST-0001-TEST")
        for text in (statement, response, trigger, self.auth):
            self.assertTrue(any("duplicate" in e for e in self.errors(text, [("other.md", text)])))
            self.assertFalse(any("duplicate" in e for e in self.errors(text)))

    def test_later_version_is_not_a_duplicate(self):
        other = self.auth.replace("record_version: 1", "record_version: 2", 1)
        self.assertFalse(self.errors(self.auth, [("v2.md", other)]))

    def test_new_edition_keeps_the_schedules(self):
        new = self.auth.replace("version: v1.0.2\n  date: '2026-12-26'", "version: v1.0.3\n  date: '2026-12-30'")
        self.assertEqual(new.count("v1.0.3"), 2)
        self.assertFalse(self.errors(new))
        mixed = new.replace("version: v1.0.3\n  date: '2026-12-30'", "version: v1.0.2\n  date: '2026-12-26'", 1)
        self.assertTrue(any("must name Core Requirements" in e for e in self.errors(mixed)))
        missing = re.sub(r"(?m)^\| bodily \|.*\n", "", new)
        self.assertTrue(any("every harm category" in e for e in self.errors(missing)))

    def test_private_identifiers(self):
        found = self.base.check(self.auth + "\nCall 212-555-0187 about 123-45-6789 [S1].\n")
        self.assertTrue(any("Social Security" in e for e in found.errors))
        self.assertTrue(any("telephone" in e for e in found.reviews))
        self.assertFalse(any("Social Security" in e for e in self.errors(self.auth)))

    def test_private_and_shareable_copies_may_share_an_id(self):
        shared = h.fixture("TEST-GOOD-WITNESS-NEW-LAYOUT")
        private = h.fixture("TEST-GOOD-WITNESS-NEW-LAYOUT-FULL-COPY")
        rid = re.search(r"(?m)^report_id: (.*)$", shared).group(1)
        private = re.sub(r"(?m)^report_id: .*$", "report_id: " + rid, private)
        self.assertRegex(private, v.FULL_COPY_RE)
        self.assertFalse(any("duplicate" in e for e in self.errors(shared, [("private.md", private)])))


if __name__ == "__main__":
    unittest.main()
