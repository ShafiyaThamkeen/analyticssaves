"""Build page drafts in the same Word layout as the existing HLB HAMT SugarAI drafts.

The Pharma draft is used as the template so fonts, colours and spacing match exactly.
"""
import copy
import docx
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

TEMPLATE = __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))), "SugarAI CRM - Pharma .docx")


def _find(doc, startswith):
    for p in doc.paragraphs:
        if p.text.strip().startswith(startswith):
            return copy.deepcopy(p._p)
    raise ValueError(startswith)


class Builder:
    def __init__(self):
        self.doc = docx.Document(TEMPLATE)
        d = self.doc
        self.proto = {
            "title": _find(d, "SugarAI CRM - Pharma"),
            "section": _find(d, "1. Hero"),
            "sub": _find(d, "Hero side panel"),
            "field": _find(d, "●  Eyebrow"),
            "item": _find(d, "1. One HCP"),
            "q": _find(d, "Q: How does"),
            "a": _find(d, "Every sample"),
        }
        self.tbl_proto = copy.deepcopy(d.tables[0]._tbl)
        body = d.element.body
        for el in list(body):
            if el.tag != qn("w:sectPr"):
                body.remove(el)
        self.body = body
        self.sectPr = body.find(qn("w:sectPr"))

    # ---------- low-level helpers ----------
    def _append(self, el):
        self.sectPr.addprevious(el)

    @staticmethod
    def _clear_runs(p):
        for child in list(p):
            if child.tag != qn("w:pPr"):
                p.remove(child)

    @staticmethod
    def _run(text, bold=False, italic=False, rpr_src=None, color=None):
        r = OxmlElement("w:r")
        if rpr_src is not None:
            r.append(copy.deepcopy(rpr_src))
        rpr = r.find(qn("w:rPr"))
        if (bold or italic or color) and rpr is None:
            rpr = OxmlElement("w:rPr")
            r.insert(0, rpr)
        if bold and rpr.find(qn("w:b")) is None:
            rpr.insert(0, OxmlElement("w:b"))
        if italic:
            rpr.append(OxmlElement("w:i"))
        if color:
            c = OxmlElement("w:color")
            c.set(qn("w:val"), color)
            rpr.append(c)
        t = OxmlElement("w:t")
        t.text = text
        t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
        r.append(t)
        return r

    def _para(self, kind, runs):
        p = copy.deepcopy(self.proto[kind])
        first_rpr = None
        for r in p.iter(qn("w:r")):
            first_rpr = r.find(qn("w:rPr"))
            break
        self._clear_runs(p)
        for text, bold, italic in runs:
            src = first_rpr if kind in ("title", "section", "sub") else None
            p.append(self._run(text, bold=bold, italic=italic, rpr_src=src))
        self._append(p)

    # ---------- public API ----------
    def title(self, text):
        self._para("title", [(text, False, False)])

    def section(self, text):
        self._para("section", [(text, False, False)])

    def sub(self, text):
        self._para("sub", [(text, False, False)])

    def field(self, label, value):
        self._para("field", [("●  ", False, False), (f"{label}: ", True, False), (value, False, False)])

    def items(self, rows, numbered=True):
        for i, (h, c) in enumerate(rows, 1):
            head = f"{i}. {h}" if numbered else h
            self._para("item", [(head, True, False), (f" - {c}", False, False)])

    def faq(self, qa):
        for q, a in qa:
            self._para("q", [(f"Q: {q}", True, False)])
            self._para("a", [(a, False, False)])

    def note(self, text):
        p = copy.deepcopy(self.proto["a"])
        self._clear_runs(p)
        p.append(self._run(text, italic=True, color="7F7F7F"))
        self._append(p)

    def table(self, headers, rows, widths=None):
        n = len(headers)
        total = 9780
        if widths is None:
            widths = [total // n] * n
            widths[-1] = total - sum(widths[:-1])
        tbl = copy.deepcopy(self.tbl_proto)
        grid = tbl.find(qn("w:tblGrid"))
        for g in list(grid):
            grid.remove(g)
        for w in widths:
            g = OxmlElement("w:gridCol")
            g.set(qn("w:w"), str(w))
            grid.append(g)
        trs = tbl.findall(qn("w:tr"))
        hdr_tr, body_tr = trs[0], trs[1]
        for tr in trs:
            tbl.remove(tr)

        def make_row(proto_tr, values, bold=False):
            tr = copy.deepcopy(proto_tr)
            tcs = tr.findall(qn("w:tc"))
            tc_proto = tcs[0]
            for tc in tcs:
                tr.remove(tc)
            for val, w in zip(values, widths):
                tc = copy.deepcopy(tc_proto)
                tc.find(qn("w:tcPr")).find(qn("w:tcW")).set(qn("w:w"), str(w))
                p = tc.find(qn("w:p"))
                rpr = None
                for r in p.iter(qn("w:r")):
                    rpr = r.find(qn("w:rPr"))
                    break
                self._clear_runs(p)
                p.append(self._run(str(val), bold=bold, rpr_src=rpr))
                tr.append(tc)
            return tr

        tbl.append(make_row(hdr_tr, headers))
        for row in rows:
            tbl.append(make_row(body_tr, row))
        self._append(tbl)
        # spacer paragraph after each table, as in the template
        sp = OxmlElement("w:p")
        self._append(sp)

    def save(self, path):
        self.doc.save(path)


def build_page(page, path):
    b = Builder()
    b.title(page["doc_title"])
    b.section("Page metadata & SEO")
    m = page["meta"]
    b.table(["Element", "Content"], [
        ["Page title", m["title"]],
        ["Meta description", m["description"]],
        ["Primary keywords", m["primary"]],
        ["Secondary keywords", m["secondary"]],
    ], widths=[2475, 7305])
    for sec in page["sections"]:
        b.section(sec["h"])
        for block in sec["blocks"]:
            kind = block[0]
            if kind == "fields":
                for label, value in block[1]:
                    b.field(label, value)
            elif kind == "sub":
                b.sub(block[1])
            elif kind == "items":
                b.items(block[1])
            elif kind == "table":
                b.table(block[1], block[2], block[3] if len(block) > 3 else None)
            elif kind == "faq":
                b.faq(block[1])
            elif kind == "para":
                b._para("a", [(block[1], False, False)])
            elif kind == "note":
                pass  # writer notes are kept out of the client-format document
    b.save(path)


def copy_words(page):
    """Count words of reader-facing copy (excludes metadata, labels and writer notes)."""
    n = 0
    for sec in page["sections"]:
        for block in sec["blocks"]:
            kind = block[0]
            if kind == "fields":
                n += sum(len(v.split()) for _, v in block[1])
            elif kind == "items":
                n += sum(len(h.split()) + len(c.split()) for h, c in block[1])
            elif kind == "table":
                n += sum(len(str(c).split()) for row in block[2] for c in row)
            elif kind == "faq":
                n += sum(len(q.split()) + len(a.split()) for q, a in block[1])
            elif kind == "para":
                n += len(block[1].split())
    return n
