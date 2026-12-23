import copy
import json
import unittest

import engine as e

ACCOUNTS = json.loads((e.HERE / "accounts.json").read_text())
A = ACCOUNTS[0]


class Rules(unittest.TestCase):
    def test_who_qualifies(self):
        self.assertEqual([e.qualify(a)[0] for a in ACCOUNTS],
                         ["qualified"] * 5 + ["not a fit", "on hold", "needs review"])

    def test_invented_quote_is_caught(self):
        fact = dict(claim="x", quote="opened its ninth and tenth clinics", source_id="alderway-1")
        self.assertEqual(e.check_research(dict(facts=[fact]), A), [])
        self.assertTrue(e.check_research(dict(facts=[dict(fact, quote="opened 40 clinics")]), A))
        self.assertTrue(e.check_research(dict(facts=[dict(fact, source_id="alderway-2")]), A))
        self.assertTrue(e.check_research(dict(facts=[]), A))

    def test_draft_checks(self):
        ok = dict(subject="new clinics", body="Hi Dana, 1,400 consults a month is a lot of paperwork.")
        self.assertEqual(e.check_draft(ok, A), [])
        self.assertTrue(e.check_draft(dict(ok, body="Hi Dana, we save clinics 73% of their time."), A))
        self.assertTrue(e.check_draft(dict(ok, body="I noticed you opened clinics."), A))
        self.assertTrue(e.check_draft(dict(ok, body="word " * 100), A))

    def test_opt_out_always_wins(self):
        r = dict(category="unsubscribe", follow_up_date="2027-04-01", reply_draft="One more thing")
        self.assertEqual(e.after_reply(r), dict(stage="do not contact", due="", response=""))

    def test_later_needs_a_future_date(self):
        r = dict(category="later", follow_up_date="", reply_draft="ok")
        self.assertEqual(e.after_reply(r)["stage"], "needs review")
        self.assertEqual(e.after_reply(dict(r, follow_up_date="2027-04-01"))["due"], "2027-04-01")

    def test_bad_draft_gets_one_retry_then_a_person(self):
        class Fake:
            calls = 0
            def ask(self, task, schema, data):
                if schema is e.RESEARCH:
                    return dict(facts=[dict(claim="", quote="opened its ninth and tenth clinics", source_id="alderway-1")])
                self.calls += 1
                return dict(subject="hi", body="We save 73%")
        fake = Fake()
        row = e.run([copy.deepcopy(A)], fake, lambda r: self.fail("must not reach approval"))[0]
        self.assertEqual((fake.calls, row["stage"], row["sent"]), (2, "needs review", False))

    def test_follow_up_skips_weekends(self):
        self.assertEqual(e.add_workdays(e.date(2026, 12, 23), 5), e.date(2026, 12, 30))

    def test_recorded_run_keeps_every_draft(self):
        rows = {r["company"]: r for r in e.run(ACCOUNTS, e.Agent(live=False), lambda r: True)}
        self.assertTrue(all(isinstance(r["draft"], dict) for r in rows.values() if r["sent"]))
        self.assertIn("body", rows["Eastlake Dermatology Partners"]["follow_up"])
        self.assertEqual(rows["Dunmere Pain & Spine"]["response"], "")

    def test_nothing_sent_without_approval(self):
        rows = e.run(ACCOUNTS, e.Agent(live=False), lambda r: False)
        self.assertFalse(any(r["sent"] or r["replied"] for r in rows))


if __name__ == "__main__":
    unittest.main()
