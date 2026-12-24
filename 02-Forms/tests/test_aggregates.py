"""Synthetic counting regressions. No real data or external service."""
import sys
import unittest
from datetime import date
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from aggregate_records import compute, load_examples, correspondence_clock

def card(v=1, day="2026-01-01"):
    return {"record_id":"card","record_version":v,"prepared_date":day,
            "form":{"name":"registration_card"},"institution":{"type":"government"},
            "powers":[{"power_id":"P1"},{"power_id":"P2"}]}

def evaluation(rid, finding, v=1, cv=1, day="2026-02-01"):
    return {"record_id":rid,"record_version":v,"prepared_date":day,
            "form":{"name":"power_evaluation"},"card_ref":{"record_id":"card","record_version":cv},
            "core_requirements":{"version":"v1.2.3","date":"2026-12-20"},
            "powers":[{"power_id":"P1","findings":{"stop_paths":finding}}]}

def report(rid, v=1, filed="2026-03-01", incident="2026-02-01", power="P1"):
    return {"report_id":rid,"report_version":v,"filed_date":filed,"incident_date":incident,
            "record_id":"card","power_id":power}

class Counts(unittest.TestCase):
    def compute(self,rows,as_of="2026-04-01"):
        return compute(rows,date.fromisoformat(as_of),{"government":"GOV"},window_days=30)

    def test_examples(self):
        rows,_=load_examples()
        result=self.compute(rows,"2026-12-22")
        self.assertEqual((result["institutions"],result["powers"]),(33,88))
        self.assertEqual(result["institution_record_versions"],34)
        self.assertEqual(result["witness_reports"]["total"],5)
        self.assertEqual(result["authority_responses"]["total"],3)
        self.assertEqual(result["stop_triggers"]["total"],1)
        self.assertEqual(sum(x["powers"] for x in result["findings_grouped"]["sector"].values()),88)
        self.assertIsNone(result["verified_incidents"])
        self.assertEqual(result["correspondence_clock"],{})

    def test_insurance_examples(self):
        rows,_=load_examples()
        result=self.compute(rows,"2026-12-23")
        self.assertEqual((result["institutions"],result["powers"],result["split_evaluations"]),(34,91,1))
        self.assertEqual(result["witness_reports"]["total"],8)
        self.assertEqual(result["stop_triggers"]["total"],2)
        self.assertEqual(result["institutions_by_function"]["INS"],1)
        self.assertEqual(result["findings_grouped"]["function"]["INS"]["powers"],3)
        reports=[x for x in result["witness_reports"]["by_power"] if x["card_id"]=="SCBP-REG-EXAMPLE-PROPERTY-INSURER"]
        self.assertEqual([(x["power_id"],x["total"]) for x in reports],[("P2",2)])
        self.assertIsNone(result["distinct_people"])
        self.assertIsNone(result["determined_patterns"])

    def test_revisions_distinct_evaluations_and_disagreement(self):
        d=self.compute([card(),evaluation("e1","conforming"),evaluation("e1","not_conforming",v=2,day="2026-03-01"),evaluation("e2","conforming")])
        self.assertEqual((d["institutions"],d["powers"],d["split_evaluations"],d["split_evaluation_versions"]),(1,2,2,3))
        self.assertEqual(d["findings_by_core_edition"]["v1.2.3 (2026-12-20)"]["stop_paths"],{"mixed":1,"not_evaluated":1})

    def test_same_label_distinct_editions(self):
        older = evaluation("old", "conforming")
        newer = evaluation("new", "not_conforming")
        older["core_requirements"] = {"version":"v1","date":"2026-11-05"}
        newer["core_requirements"] = {"version":"v1","date":"2026-12-23"}
        result = self.compute([card(), older, newer])["findings_by_core_edition"]
        self.assertEqual(result["v1 (2026-11-05)"]["stop_paths"], {"conforming":1,"not_evaluated":1})
        self.assertEqual(result["v1 (2026-12-23)"]["stop_paths"], {"not_conforming":1,"not_evaluated":1})

    def test_future_card_and_old_evaluation(self):
        r=[card(),card(2,"2026-03-02"),evaluation("e1","conforming")]
        self.assertEqual(self.compute(r,"2026-02-15")["historical_or_unmatched_evaluations"],0)
        self.assertEqual(self.compute(r)["historical_or_unmatched_evaluations"],1)

    def test_report_corrections_and_filing_vs_event_date(self):
        rows=[card(),report("a"),report("a",2,"2026-03-20","2026-02-01"),report("b",incident="UNKNOWN",power="UNKNOWN"),
              report("c",filed="2026-05-01")]
        d=self.compute(rows)
        self.assertEqual(d["witness_reports"]["total"],2)
        self.assertEqual(d["witness_reports"]["versions"],3)
        self.assertEqual(d["witness_reports"]["filed_in_window"],1)
        self.assertEqual(d["witness_reports"]["event_in_window"],0)
        self.assertEqual(d["witness_reports"]["event_date_unknown"],1)
        self.assertEqual(d["witness_reports"]["unlinked_or_historical"],1)
        self.assertIsNone(d["distinct_people"])
        self.assertIsNone(d["determined_patterns"])

    def test_duplicate_version_fails(self):
        with self.assertRaises(ValueError): self.compute([card(),card()])

    def test_clock(self):
        ref={"record_id":"e1","record_version":2}
        sent={"response_to":ref,"verified_delivery":True,"delivered_date":"2026-02-01","response_due":"2026-03-03"}
        wrong={"response_to":{"record_id":"e1","record_version":1},"authorized_by_institution":True,"filed_date":"2026-02-15"}
        late={"response_to":ref,"authorized_by_institution":True,"filed_date":"2026-03-04"}
        ontime={**late,"filed_date":"2026-03-03"}
        self.assertEqual(correspondence_clock([sent],[wrong],date(2026,3,3)),{"waiting":1})
        self.assertEqual(correspondence_clock([sent],[wrong],date(2026,3,4)),{"no_documented_response":1})
        self.assertEqual(correspondence_clock([sent],[wrong,late],date(2026,3,4)),{"answered_late":1})
        self.assertEqual(correspondence_clock([sent],[wrong,ontime],date(2026,3,3)),{"answered_in_time":1})
        self.assertEqual(correspondence_clock([{**sent,"verified_delivery":False}],[],date(2026,3,4)),{"delivery_or_window_not_established":1})

if __name__=="__main__":
    unittest.main()
