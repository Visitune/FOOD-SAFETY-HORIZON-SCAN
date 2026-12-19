"""ANSVSA (RO) food safety scraper — uses Gemini for HTML extraction."""
from __future__ import annotations
from scrapers._base import GenericGeminiScraper


class ANSVSAScraper(GenericGeminiScraper):
    AGENCY = "ANSVSA (RO)"
    COUNTRY = "Romania"
    INDEX_URLS = ['https://www.ansvsa.ro/blog/category/retragere-produse-alimentare/retragere-alimente-2026/']
    LANGUAGE = "ro"
