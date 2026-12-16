"""Demo sintética: intenção -> autorização -> operação aprovada -> auditoria.
Sem SQL livre, sem dados reais."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Decision:
    allowed: bool
    reason: str

APPROVED_METRICS = {
    "finance-read": {"open_items_summary"},
    "sales-read": {"sales_summary"},
}
# Catálogo fixo: o modelo escolhe a métrica, nunca escreve SQL.
QUERY_CATALOG = {
    "open_items_summary": "SELECT category, COUNT(*) AS item_count FROM approved_financial_view "
                          "WHERE company_id = :company_id AND due_date >= :start_date "
                          "AND due_date < :end_date GROUP BY category FETCH FIRST :row_limit ROWS ONLY",
    "sales_summary": "SELECT channel, COUNT(*) AS order_count FROM approved_sales_view "
                     "WHERE company_id = :company_id AND order_date >= :start_date "
                     "AND order_date < :end_date GROUP BY channel FETCH FIRST :row_limit ROWS ONLY",
}

def authorize(*, user_scopes, company_id, allowed_companies, metric):
    if company_id not in allowed_companies:
        return Decision(False, "company_not_allowed")
    if metric not in QUERY_CATALOG:
        return Decision(False, "metric_not_in_catalog")
    if not any(metric in APPROVED_METRICS.get(s, set()) for s in user_scopes):
        return Decision(False, "metric_not_allowed")
    return Decision(True, "approved")

def run_query(*, user_scopes, company_id, allowed_companies, metric, row_limit=100):
    decision = authorize(user_scopes=user_scopes, company_id=company_id,
                         allowed_companies=allowed_companies, metric=metric)
    audit = {"event": "approved_business_query", "company_ref": company_id,
             "operation": metric, "decision": "allow" if decision.allowed else "deny",
             "reason": decision.reason, "data_classification": "synthetic"}
    if not decision.allowed:
        return {"rows": [], "audit": audit}
    limit = min(row_limit, 500)
    # Execução simulada sobre dados sintéticos (nenhum banco real).
    rows = [{"category": "[SINTETICO] exemplo", "item_count": 3}][:limit]
    return {"rows": rows, "sql_template": QUERY_CATALOG[metric], "audit": audit}

if __name__ == "__main__":
    ok = run_query(user_scopes={"finance-read"}, company_id="company-demo-a",
                   allowed_companies={"company-demo-a"}, metric="open_items_summary")
    print("permitido:", ok["rows"], "| auditoria:", ok["audit"])
    denied = run_query(user_scopes={"finance-read"}, company_id="company-demo-b",
                       allowed_companies={"company-demo-a"}, metric="open_items_summary")
    print("negado (outra empresa):", denied["audit"])
    free = run_query(user_scopes={"finance-read"}, company_id="company-demo-a",
                     allowed_companies={"company-demo-a"}, metric="DROP TABLE x")
    print("negado (fora do catalogo):", free["audit"])
