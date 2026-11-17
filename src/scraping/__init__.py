"""Paper ingestion and scraping module for arXiv scientific articles."""

from .arxiv_scraper import (
    fetch_papers,
    get_full_text_html,
    get_full_text_pdf,
    parse_sections,
    extract_hypothesis_candidates,
)

__all__ = [
    "fetch_papers",
    "get_full_text_html",
    "get_full_text_pdf",
    "parse_sections",
    "extract_hypothesis_candidates",
]
