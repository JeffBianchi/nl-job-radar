"""Rule-based reading of a job ad: languages, tools and seniority."""
import re
from dataclasses import dataclass, field

LANGUAGES = {
    "english": r"english|engels",
    "dutch": r"dutch|nederlands(?:e taal)?",
    "french": r"french|fran[cç]ais|frans",
    "german": r"german|duits|deutsch",
    "portuguese": r"portuguese|portugu[eê]s",
}

TOOLS = {
    "Python": r"python",
    "TypeScript": r"typescript",
    "JavaScript": r"javascript",
    "React": r"react(?:\.js)?",
    "Node.js": r"node(?:\.js|js)",
    "C#/.NET": r"c#|\.net",
    "Java": r"java",
    "SQL": r"sql|postgres(?:ql)?",
    "Docker": r"docker",
    "Kubernetes": r"kubernetes|k8s",
    "Azure": r"azure",
    "AWS": r"aws",
    "LangChain": r"lang ?chain|lang ?graph",
    "RAG": r"rag|retrieval[- ]augmented",
    "MCP": r"mcp|model context protocol",
    "n8n": r"n8n",
    "Playwright": r"playwright",
    "Power Platform": r"power (?:platform|automate|apps)|copilot studio",
    "Dynamics 365": r"dynamics ?365|dataverse",
}

# Phrases that turn a mention into "nice to have".
OPTIONAL = (r"nice to have|is a plus|a plus|an advantage|a bonus|advantage|no \w+ needed|preferred|not required|not a must|"
            r"no need|helpful|not needed|not necessary|welcome but|een pr[eé]|is mooi meegenomen")

SENIORITY = [  # checked in this order, on the title only
    ("intern", r"intern|internship|stage|stagiair"),
    ("junior", r"junior|graduate|entry[- ]level|starter"),
    ("lead", r"lead|principal|staff|head of"),
    ("senior", r"senior|sr\."),
    ("medior", r"medior|mid[- ]level"),
]


def _word(pattern):
    return re.compile(r"(?<![\w])(?:%s)(?![\w])" % pattern, re.IGNORECASE)


def _clauses(text):
    """Sentences, list items and comma-separated parts.

    "English required, German preferred" holds two different demands.
    """
    return [c for c in re.split(r"\n|[;,]|(?<=[.!?])\s+|\band (?=\w+ is\b)", text) if c.strip()]


@dataclass
class Result:
    required: list = field(default_factory=list)
    optional: list = field(default_factory=list)
    tools: list = field(default_factory=list)
    seniority: str = "unspecified"


def languages(text):
    required, optional = set(), set()
    for clause in _clauses(text):
        is_optional = bool(_word(OPTIONAL).search(clause))
        for name, pattern in LANGUAGES.items():
            # "Dutch company" or "the French market" describe a business, not a skill.
            business = r"(?:%s)\s+(?:company|market|clients?|customers?|team|office|law)" % pattern
            cleaned = _word(business).sub(" ", clause)
            if _word(pattern).search(cleaned):
                (optional if is_optional else required).add(name)
    return sorted(required), sorted(optional - required)


def tools(text):
    return [name for name, pattern in TOOLS.items() if _word(pattern).search(text)]


def seniority(text):
    """Level from the title; otherwise from the years of experience asked."""
    title = text.strip().splitlines()[0] if text.strip() else ""
    for level, pattern in SENIORITY:
        if _word(pattern).search(title):
            return level
    years = [int(y) for y in re.findall(r"(\d+)\+?\s*(?:years?|jaar)", text, re.IGNORECASE)]
    if years:
        most = max(years)
        return "senior" if most >= 5 else "medior" if most >= 2 else "junior"
    return "unspecified"


def classify(text):
    required, optional = languages(text)
    return Result(required, optional, tools(text), seniority(text))
