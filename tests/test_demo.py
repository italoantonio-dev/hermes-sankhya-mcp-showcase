import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "demo"))
from demo import authorize, run_query

class TestAuthorization(unittest.TestCase):
    def test_user_cannot_cross_company_boundary(self):
        d = authorize(user_scopes={"finance-read"}, company_id="company-demo-b",
                      allowed_companies={"company-demo-a"}, metric="open_items_summary")
        self.assertFalse(d.allowed); self.assertEqual(d.reason, "company_not_allowed")
    def test_metric_outside_catalog_is_denied(self):
        d = authorize(user_scopes={"finance-read"}, company_id="company-demo-a",
                      allowed_companies={"company-demo-a"}, metric="SELECT * FROM users")
        self.assertFalse(d.allowed)
    def test_scope_without_metric_is_denied(self):
        d = authorize(user_scopes={"sales-read"}, company_id="company-demo-a",
                      allowed_companies={"company-demo-a"}, metric="open_items_summary")
        self.assertFalse(d.allowed)
    def test_approved_metric_runs_with_audit(self):
        r = run_query(user_scopes={"finance-read"}, company_id="company-demo-a",
                      allowed_companies={"company-demo-a"}, metric="open_items_summary")
        self.assertTrue(r["rows"]); self.assertEqual(r["audit"]["decision"], "allow")
    def test_denial_is_auditable_and_returns_no_rows(self):
        r = run_query(user_scopes=set(), company_id="company-demo-a",
                      allowed_companies={"company-demo-a"}, metric="sales_summary")
        self.assertEqual(r["rows"], []); self.assertEqual(r["audit"]["decision"], "deny")

if __name__ == "__main__":
    unittest.main()
