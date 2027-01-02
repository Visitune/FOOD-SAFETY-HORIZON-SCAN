"""Publication by fixed rules: what gets published, what stays in Pending."""
from pipeline.merge_master import publish_by_rules


def _row(n, **kw):
    row = {"Date": "2026-12-30", "Source": "FSANZ (AU)", "Company": f"Firm {n}",
           "Brand": "B", "Product": f"P{n}", "Pathogen": "Listeria monocytogenes",
           "Reason": "Listeria contamination", "URL": f"https://example.org/r/{n}",
           "Notes": "", "Status": "pending", "_url_check": {"ok": True}}
    row.update(kw)
    return row


def test_publishes_a_clean_row_and_completes_a_missing_pathogen():
    new, kept = publish_by_rules(
        [_row(1), _row(2, Pathogen="", Status="pending_enrichment")], [])
    assert len(new) == 2 and kept == []


def test_holds_without_rejecting():
    rows = [
        _row(3, Reason="Undeclared allergen (milk)."),
        _row(4, _url_check={"ok": False}),
        _row(5, Pathogen="", Reason="Foreign matter", Status="pending_enrichment"),
    ]
    new, kept = publish_by_rules(rows, [])
    assert new == [] and len(kept) == 3
    assert all(r["Status"] != "rejected" for r in kept)
