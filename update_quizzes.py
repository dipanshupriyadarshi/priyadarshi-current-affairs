#!/usr/bin/env python3
"""
Auto-Updater for Priyadarshi Edutech Current Affairs Portal
-----------------------------------------------------------
Scans Quizes/ (*.html) and PDFs/ (*.pdf), links matching tests & PDFs,
extracts all MCQs for the Random Mock Test Generator, and extracts page-wise
PDF text for Global All-PDF Search.

Generated files:
  - quizzes.json & quizzes-data.js   (Catalog metadata)
  - questions-bank.js                (Master MCQ bank for Random Mock Builder)
  - search-index.js                  (Page-wise text for Global All-PDF Search)

Usage:
    python update_quizzes.py
"""

import os
import re
import html
import json

QUIZ_DIR = "Quizes"
PDF_DIR = "PDFs"
EXTERNAL_PDF_MAP = "external_pdfs.json"

JSON_OUT = "quizzes.json"
JS_OUT = "quizzes-data.js"
QBANK_JS = "questions-bank.js"
SEARCH_JS = "search-index.js"

try:
    import pypdfium2 as pdfium
    HAS_PDFIUM = True
except Exception:
    HAS_PDFIUM = False

try:
    from pypdf import PdfReader
    HAS_PYPDF = True
except Exception:
    HAS_PYPDF = False

MONTH_MAP = [
    ("jan", "Jan"), ("feb", "Feb"), ("mar", "Mar"), ("apr", "Apr"),
    ("may", "May"), ("jun", "Jun"), ("jul", "Jul"), ("aug", "Aug"),
    ("sep", "Sep"), ("oct", "Oct"), ("nov", "Nov"), ("dec", "Dec"),
]

def detect_year(filename, title):
    m = re.match(r'^(\d{4})_', filename)
    if m:
        return int(m.group(1))
    m2 = re.search(r'\b(20\d{2})\b', title)
    if m2:
        return int(m2.group(1))
    return 2026

def detect_test_num(filename, fallback_idx):
    m = re.search(r'_(\d+)\.(?:html|pdf)$', filename, re.I)
    if m:
        return int(m.group(1))
    m2 = re.search(r'(\d+)', filename)
    if m2:
        return int(m2.group(1))
    return fallback_idx

def detect_month(year, num, title):
    t = title.lower()
    for short, label in MONTH_MAP:
        if re.search(rf'\b{short}[a-z]*[\s,\-]*{year}\b', t):
            return f"{label} {year}"
    parens = re.findall(r'\(([^)]+)\)', t)
    for p in reversed(parens):
        for short, label in MONTH_MAP:
            if re.search(rf'\b{short}[a-z]*\b', p):
                ym = re.search(r'\b(20\d{2})\b', p)
                y = ym.group(1) if ym else str(year)
                return f"{label} {y}"
    if year == 2026:
        if num <= 8: return "Jan 2026"
        if num <= 18: return "Feb 2026"
        if num <= 25: return "Mar 2026"
        if num <= 33: return "Apr 2026"
        if num <= 42: return "May 2026"
        if num <= 53: return "Jun 2026"
        if num <= 64: return "Jul 2026"
        if num <= 73: return "Aug 2026"
        if num <= 82: return "Sep 2026"
        if num <= 90: return "Oct 2026"
        if num <= 98: return "Nov 2026"
        return "Dec 2026"
    return f"General {year}"

def detect_topics(title):
    t = title.lower()
    cats = []
    if any(k in t for k in ["bihar", "saat nischay", "patna", "sinha library", "gandak", "sone", "vishnupad", "nitish setu", "gayaji"]):
        cats.append("Bihar Special")
    if any(k in t for k in ["on the map", "map-based", "map key", "pins", "spatial"]):
        cats.append("Map Special")
    if any(k in t for k in ["budget", "gdp", "economic survey", "rbi", "cpi", "iip", "wpi", "gst", "finance commission", "plfs", "nfhs", "census", "economy", "fiscal", "ipo", "upi", "bond", "gsva", "crop", "data"]):
        cats.append("Economy & Budget")
    if any(k in t for k in ["scheme", "polity", "bill", "act", "sc ruling", "supreme court", "portal", "committee", "election", "governor", "rajya sabha", "ucc", "judiciary", "statutory", "nhrc", "governance", "mission"]):
        cats.append("Polity & Schemes")
    if any(k in t for k in ["defence", "space", "sci-tech", "ai", "semiconductor", "ramsar", "wildlife", "environment", "infra", "exercise", "artemis", "pfbr", "starship", "eos-", "isro", "nuclear", "cyclone", "biosphere", "climate", "cop"]):
        cats.append("Sci-Tech & Defence")
    if any(k in t for k in ["world", "summit", "brics", "g7", "sco", "fta", "cepa", "ceta", "bilateral", "global visit", "wto", "unccd", "icj", "treaty", "tariff", "opec", "unga", "indus waters", "nepal"]):
        cats.append("IR & Summits")
    if any(k in t for k in ["sport", "award", "padma", "nobel", "book", "obituar", "olympic", "fifa", "cwg", "asian games", "days", "index", "indices", "rank", "chess", "cannes", "film", "record", "gi tag", "unesco", "heritage", "festival"]):
        cats.append("Sports & Awards")
    if not cats:
        cats.append("Current Affairs")
    return cats

def extract_questions_from_html(raw_html):
    """Extract const QUESTIONS = [...] JSON array from any standalone quiz HTML file."""
    for pat in [r'(?:const|let|var)\s+QUESTIONS\s*=\s*', r'window\.QUESTIONS\s*=\s*']:
        m = re.search(pat, raw_html)
        if m:
            start = raw_html.find("[", m.end())
            if start != -1:
                try:
                    arr, _ = json.JSONDecoder().raw_decode(raw_html[start:])
                    if isinstance(arr, list):
                        return arr
                except Exception:
                    pass
    return []

def extract_pdf_info(pdf_path):
    """Return (num_pages, [page1_text, page2_text, ...]) safely."""
    pages_text = []
    if HAS_PDFIUM:
        try:
            doc = pdfium.PdfDocument(pdf_path)
            n = len(doc)
            for i in range(n):
                page = doc[i]
                tp = page.get_textpage()
                txt = tp.get_text_range() or ""
                txt = re.sub(r'\s+', ' ', txt).strip()
                pages_text.append(txt)
                tp.close()
                page.close()
            doc.close()
            return n, pages_text
        except Exception:
            pass
    if HAS_PYPDF:
        try:
            r = PdfReader(pdf_path)
            n = len(r.pages)
            for page in r.pages:
                try:
                    txt = page.extract_text() or ""
                except Exception:
                    txt = ""
                txt = re.sub(r'\s+', ' ', txt).strip()
                pages_text.append(txt)
            return n, pages_text
        except Exception:
            pass
    return 0, []

def build_catalog():
    quiz_map = {}
    if os.path.isdir(QUIZ_DIR):
        for fname in sorted(os.listdir(QUIZ_DIR)):
            if fname.lower().endswith(".html"):
                key = os.path.splitext(fname)[0]
                quiz_map[key] = os.path.join(QUIZ_DIR, fname)

    pdf_map = {}
    if os.path.isdir(PDF_DIR):
        for fname in sorted(os.listdir(PDF_DIR)):
            if fname.lower().endswith(".pdf"):
                key = os.path.splitext(fname)[0]
                pdf_map[key] = os.path.join(PDF_DIR, fname)

    ext_pdfs = {}
    if os.path.isfile(EXTERNAL_PDF_MAP):
        try:
            with open(EXTERNAL_PDF_MAP, "r", encoding="utf-8") as ef:
                ext_pdfs = json.load(ef)
        except Exception as e:
            print(f"Warning: could not parse {EXTERNAL_PDF_MAP}: {e}")

    all_keys = sorted(set(quiz_map.keys()) | set(pdf_map.keys()) | set(ext_pdfs.keys()))
    items = []
    qbank = []
    search_index = []

    for idx, key in enumerate(all_keys, 1):
        qpath = quiz_map.get(key)
        ppath = pdf_map.get(key)
        ext_url = ext_pdfs.get(key)

        raw_title = key.replace("_", " ")
        parsed_qs = []
        qcount = 0
        if qpath:
            with open(qpath, "r", encoding="utf-8", errors="replace") as fh:
                raw = fh.read()
            m = re.search(r'<title>(.*?)</title>', raw, re.S | re.I)
            if m:
                raw_title = html.unescape(m.group(1).strip())
            parsed_qs = extract_questions_from_html(raw)
            if parsed_qs:
                qcount = len(parsed_qs)
            else:
                qm = re.search(r'(\d+)\s+UPSC\s*/\s*BPSC\s+Prelims\s+Standard\s+Questions', raw, re.I)
                qcount = int(qm.group(1)) if qm else 25

        clean_title = re.sub(r'\s*\|\s*UPSC\s*&\s*BPSC\s*Prelims\s*Quiz\s*$', '', raw_title, flags=re.I)
        clean_title = re.sub(r'^Test\s+\d+\s*[—–-]\s*', '', clean_title, flags=re.I).strip()

        sample_fname = os.path.basename(qpath or ppath or (key + ".pdf"))
        year = detect_year(sample_fname, raw_title)
        num = detect_test_num(sample_fname, idx)
        month = detect_month(year, num, raw_title)
        topics = detect_topics(clean_title)
        item_id = f"{year}_{num:02d}"
        code = f"{year} • Test {num:02d}"

        pdf_rel = None
        pdf_pages = 0
        pdf_size_kb = 0
        if ppath:
            pdf_rel = f"{PDF_DIR}/{os.path.basename(ppath)}"
            pdf_pages, pages_text = extract_pdf_info(ppath)
            pdf_size_kb = round(os.path.getsize(ppath) / 1024, 1)
            if pages_text:
                search_index.append({
                    "id": item_id,
                    "code": code,
                    "year": year,
                    "month": month,
                    "title": clean_title,
                    "pages": pages_text
                })
        elif ext_url:
            pdf_rel = ext_url

        items.append({
            "id": item_id,
            "num": num,
            "year": year,
            "code": code,
            "file": f"{QUIZ_DIR}/{os.path.basename(qpath)}" if qpath else None,
            "pdf": pdf_rel,
            "pdfPages": pdf_pages,
            "pdfSizeKB": pdf_size_kb,
            "title": clean_title,
            "month": month,
            "topics": topics,
            "questions": qcount
        })

        for q_idx, q in enumerate(parsed_qs, 1):
            qid = f"{item_id}_Q{q.get('id', q_idx)}"
            qbank.append({
                "uid": qid,
                "quizId": item_id,
                "code": code,
                "year": year,
                "month": month,
                "topics": topics,
                "pdf": pdf_rel,
                "qNum": q.get("id", q_idx),
                "type": q.get("type", "Objective"),
                "topic": q.get("topic", clean_title),
                "difficulty": q.get("difficulty", "Moderate"),
                "stem": q.get("stem", ""),
                "options": q.get("options", []),
                "answer": q.get("answer", 0),
                "explanation": q.get("explanation", ""),
                "elimination": q.get("elimination", "")
            })

    items.sort(key=lambda x: (-x["year"], x["num"], x["id"]))
    search_index.sort(key=lambda x: (-x["year"], x["id"]))

    with open(JSON_OUT, "w", encoding="utf-8") as jf:
        json.dump(items, jf, ensure_ascii=False, indent=2)
    with open(JS_OUT, "w", encoding="utf-8") as jsf:
        jsf.write("// Auto-generated by update_quizzes.py\nwindow.QUIZZES_DATA = ")
        json.dump(items, jsf, ensure_ascii=False)
        jsf.write(";\n")
    with open(QBANK_JS, "w", encoding="utf-8") as qjs:
        qjs.write("// Auto-generated by update_quizzes.py\nwindow.QUESTIONS_BANK = ")
        json.dump(qbank, qjs, ensure_ascii=False, separators=(",", ":"))
        qjs.write(";\n")
    with open(SEARCH_JS, "w", encoding="utf-8") as sjs:
        sjs.write("// Auto-generated by update_quizzes.py\nwindow.PDF_SEARCH_INDEX = ")
        json.dump(search_index, sjs, ensure_ascii=False, separators=(",", ":"))
        sjs.write(";\n")

    years = sorted({x["year"] for x in items}, reverse=True)
    print(f"Success! Indexed {len(items)} modules | {len(qbank):,} MCQs | {len(search_index)} PDFs | Years: {years}")

if __name__ == "__main__":
    build_catalog()
