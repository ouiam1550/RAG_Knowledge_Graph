"""
HTML parsing utilities
"""
from bs4 import BeautifulSoup

def parse_html(html_content: str) -> str:
    soup = BeautifulSoup(html_content, "html.parser")
    paragraphs = [p.get_text(strip=True) for p in soup.find_all("p")]
    return "\n".join(paragraphs)
