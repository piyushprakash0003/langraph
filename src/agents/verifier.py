"""Verifier agent: document-authenticity checks for land records.

Runs after the Reviewer. It works ONLY on the documents the user
uploaded and indexed. It never contacts a government portal: portals
such as Bhulekh need a district selection and a captcha, which cannot
be automated, so no live record is pulled. What this agent does:

  * extract key fields from each retrieved document — Khasra / Khata
    number, owner name, area, and date;
  * flag fake-document signs — missing identifiers, placeholder text
    ("sample", "draft", "specimen"), or missing owner/date;
  * give a 0-100 trust score and a "consistent" / "suspicious" verdict;
  * flag conflicts when the same Khasra number appears under
    different owners in different documents.

The official-portal checklist for a real match lives in
docs/VERIFICATION.md — only a match on the official portal is proof
that a document is genuine.
"""

import re

from ..state import AgentState

# Khasra / Khata numbers, e.g. "Khasra No. 123", "Khata No: 45/2".
_KHASRA_RE = re.compile(
    r"(?:khasra|khata)\s*(?:no\.?|number|#)?\s*[:\-]?\s*([0-9]+(?:/[0-9]+)?)",
    re.IGNORECASE,
)
_OWNER_RE = re.compile(
    r"(?:owner|khatedar|raiyat|name of (?:the )?owner)\s*[:\-]\s*"
    r"([A-Z][A-Za-z]+(?:\s+[A-Z][A-Za-z]+){0,3})",
    re.IGNORECASE,
)
_AREA_RE = re.compile(
    r"(?:area|rakba|rakwa)\s*[:\-]?\s*([0-9]+(?:\.[0-9]+)?\s*(?:acre|acres|hectare|hectares|sq\.?\s*m|sqm|bigha|decimal|decimals)?)",
    re.IGNORECASE,
)
_DATE_RE = re.compile(
    r"\b(\d{1,2}[-/]\d{1,2}[-/]\d{2,4}|\d{4}-\d{2}-\d{2})\b"
)
_PLACEHOLDERS = ("sample", "draft", "specimen", "dummy", "lorem ipsum", "test document")


def _extract_fields(text: str, source: str) -> dict:
    khasra = _KHASRA_RE.search(text)
    owner = _OWNER_RE.search(text)
    area = _AREA_RE.search(text)
    date = _DATE_RE.search(text)
    return {
        "source": source,
        "khasra": khasra.group(1) if khasra else None,
        "owner": owner.group(1).strip() if owner else None,
        "area": area.group(1).strip() if area else None,
        "date": date.group(1) if date else None,
    }


def _fake_signs(text: str, fields: dict) -> list[str]:
    signs = []
    if not fields["khasra"]:
        signs.append("No Khasra/Khata number found in the document.")
    if not fields["owner"]:
        signs.append("No owner name found in the document.")
    if not fields["date"]:
        signs.append("No date found in the document.")
    lowered = text.lower()
    for word in _PLACEHOLDERS:
        if word in lowered:
            signs.append(f"Placeholder text found: '{word}'.")
            break
    return signs


def verifier(state: AgentState) -> AgentState:
    """Verify the retrieved documents and attach a trust report to the state."""
    docs = state.get("retrieved_docs", [])
    extracted = [_extract_fields(d.get("text", ""), d.get("source", "")) for d in docs]
    land_docs = [f for f in extracted if f["khasra"] or f["owner"]]

    if not land_docs:
        verification = {
            "checked": False,
            "reason": "No land-record fields (Khasra/Khata number or owner) "
                      "were found in the retrieved documents.",
            "extracted_fields": extracted,
            "trust_score": None,
            "verdict": "not_checked",
            "fake_signs": [],
            "conflicts": [],
        }
        return {**state, "verification": verification}

    score = 100
    signs: list[str] = []
    for fields, doc in zip(extracted, docs):
        doc_signs = _fake_signs(doc.get("text", ""), fields)
        signs.extend(f"{fields['source']}: {s}" for s in doc_signs)
        if not fields["khasra"]:
            score -= 30
        if not fields["owner"]:
            score -= 20
        if not fields["date"]:
            score -= 10
        if any("Placeholder" in s for s in doc_signs):
            score -= 25

    # Conflict check: the same Khasra number under different owners.
    owners_by_khasra: dict[str, set[str]] = {}
    for fields in land_docs:
        if fields["khasra"] and fields["owner"]:
            owners_by_khasra.setdefault(fields["khasra"], set()).add(fields["owner"].lower())
    conflicts = [
        f"Khasra {khasra} appears under different owners: "
        f"{', '.join(sorted(owners))}."
        for khasra, owners in owners_by_khasra.items()
        if len(owners) > 1
    ]
    if conflicts:
        score -= 40

    score = max(0, min(100, score))
    verdict = "consistent" if score >= 70 and not conflicts else "suspicious"

    verification = {
        "checked": True,
        "reason": "Checked the retrieved documents only. "
                  "Confirm the result on the official portal "
                  "(see docs/VERIFICATION.md).",
        "extracted_fields": extracted,
        "trust_score": score,
        "verdict": verdict,
        "fake_signs": signs,
        "conflicts": conflicts,
    }

    final = state.get("final_answer") or state.get("draft", "")
    if final:
        summary = (
            f"\n\nDocument verification: trust score {score}/100, "
            f"verdict: {verdict}."
        )
        if conflicts:
            summary += " Conflicts: " + " ".join(conflicts)
        final = final.rstrip() + summary

    return {**state, "verification": verification, "final_answer": final}
