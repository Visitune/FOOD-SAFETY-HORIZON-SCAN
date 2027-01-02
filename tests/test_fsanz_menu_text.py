"""FSANZ: the site menu must never supply the hazard (invented page)."""
from datetime import datetime, timezone
from unittest import mock

from scrapers.oceania.fsanz import FSANZScraper

PAGE = """<html><body><nav><a>Listeria</a> <a>Salmonella</a></nav><main>
<h1>UPDATED 01.02.26 | Example Foods - Test Sauce 100g</h1>
<p>Published 1 February 2026</p>
<h2>Problem:</h2><p>{problem}</p></main></body></html>"""


def _parse(problem):
    page = mock.Mock(text=PAGE.format(problem=problem))
    with mock.patch("scrapers.oceania.fsanz.fetch", return_value=page):
        stats = {"no_date": 0, "stale": 0, "no_hazard": 0,
                 "fetch_failed": 0, "no_title": 0}
        return FSANZScraper()._parse_recall_page(
            "https://example.org/r", datetime(2026, 1, 1, tzinfo=timezone.utc), stats)


def test_allergen_recall_is_not_labelled_as_a_pathogen():
    assert _parse("The presence of an undeclared allergen (peanut).") is None


def test_real_pathogen_is_kept_and_update_prefix_dropped():
    recall = _parse("Microbial (Salmonella) contamination.")
    assert recall.Pathogen.startswith("Salmonella")
    assert recall.Company == "Example Foods"
