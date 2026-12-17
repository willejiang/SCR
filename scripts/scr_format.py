"""Structured Concept Record (SCR) markup.

This is the first, deliberately conservative instantiation used in the pilot:
a dependency-parse-derived, lossless span markup.  Tags are inserted into the
surface string; stripping the tags recovers the original sentence.
"""

import re
from typing import Iterable, List, Tuple

try:
    import spacy
except ImportError:  # evaluation machines may not need the parser
    spacy = None

TAG_NAMES = [
    "CL", "CORE", "SUBJ", "OBJ", "IOBJ",
    "MOD_TIME", "MOD_LOC", "MOD_MANNER", "MOD_OTHER",
]
SPECIAL_TOKENS = []
for t in TAG_NAMES:
    SPECIAL_TOKENS.append("<" + t + ">")
    SPECIAL_TOKENS.append("</" + t + ">")

SUBJECT_DEPS = {"nsubj", "nsubjpass", "csubj", "csubjpass", "expl"}
OBJECT_DEPS = {"dobj", "obj", "iobj", "dative", "attr"}
IOBJ_DEPS = {"iobj", "dative"}
CLAUSE_DEPS = {"advcl", "ccomp", "xcomp", "relcl", "acl", "parataxis"}
FUNC_DEPS = {"det", "aux", "auxpass", "cop", "mark", "cc", "punct", "case",
             "prt", "preconj", "intj", "discourse", "vocative", "meta", "list"}
TIME_WORDS = {
    "yesterday", "today", "tomorrow", "now", "then", "later", "soon",
    "always", "never", "sometimes", "often", "recently", "already", "still",
    "before", "after", "during", "while", "when", "once", "early", "late",
}
LOC_WORDS = {
    "here", "there", "everywhere", "nowhere", "inside", "outside", "upstairs",
    "downstairs", "home", "abroad", "nearby", "away",
}
MANNER_WORDS = {
    "well", "fast", "slowly", "quickly", "carefully", "quietly", "loudly",
    "easily", "hard", "badly", "together", "alone", "again",
}
MONTHS = {
    "january", "february", "march", "april", "may", "june", "july",
    "august", "september", "october", "november", "december",
}
DAYS = {
    "monday", "tuesday", "wednesday", "thursday", "friday", "saturday",
    "sunday", "today", "tomorrow", "yesterday", "tonight",
}
TIME_PREPS = {"in", "on", "at", "during", "after", "before", "since", "until", "by"}
LOC_PREPS = {"on", "in", "at", "under", "over", "near", "inside", "outside",
             "behind", "beside", "between", "among", "across", "along",
             "around", "through", "into", "onto", "off", "above", "below",
             "beneath", "atop", "against", "toward", "towards"}
MANNER_PREPS = {"with", "without", "by", "like", "as"}


def is_time_token(tok) -> bool:
    low = tok.text.lower()
    if low in TIME_WORDS or low in MONTHS or low in DAYS:
        return True
    return tok.ent_type_ in {"DATE", "TIME"}


def prep_label(tok) -> str:
    low = tok.text.lower()
    pobj = next((c for c in tok.children if c.dep_.lower() == "pobj"), None)
    if low in MANNER_PREPS:
        return "MOD_MANNER"
    if low in TIME_PREPS:
        if pobj is not None and is_time_token(pobj):
            return "MOD_TIME"
        if low in {"during", "after", "before", "since", "until"}:
            return "MOD_TIME"
    if low in LOC_PREPS:
        return "MOD_LOC"
    return "MOD_OTHER"


def advmod_label(tok) -> str:
    low = tok.lemma_.lower()
    if low in TIME_WORDS or tok.dep_.lower() in {"tmod", "npadvmod"}:
        return "MOD_TIME"
    if low in LOC_WORDS:
        return "MOD_LOC"
    if low in MANNER_WORDS or tok.text.lower().endswith("ly"):
        return "MOD_MANNER"
    return "MOD_OTHER"


def role_for_child(tok) -> str | None:
    """Return a role tag for a direct child, or None for a clause/raw token."""
    dep = tok.dep_.lower()
    if dep in SUBJECT_DEPS:
        return "SUBJ"
    if dep in IOBJ_DEPS:
        return "IOBJ"
    if dep in OBJECT_DEPS:
        return "OBJ"
    if dep in CLAUSE_DEPS:
        return None
    if dep == "conj":
        # Verb coordination is a clause; nominal coordination is a modifier.
        if tok.pos_ in {"VERB", "AUX"} or any(
            c.dep_.lower() in SUBJECT_DEPS | OBJECT_DEPS for c in tok.children
        ):
            return None
        return "MOD_OTHER"
    if dep == "prep":
        return prep_label(tok)
    if dep == "advmod":
        return advmod_label(tok)
    if dep in {"npadvmod", "tmod"}:
        return "MOD_TIME"
    if dep in {"amod", "nummod", "quantmod", "poss", "predet", "neg", "appos",
               "acomp", "oprd"}:
        return "MOD_OTHER"
    if dep in FUNC_DEPS:
        return None
    return None


def is_clause_token(tok) -> bool:
    dep = tok.dep_.lower()
    if dep in CLAUSE_DEPS:
        return True
    if dep == "conj" and (
        tok.pos_ in {"VERB", "AUX"}
        or any(c.dep_.lower() in SUBJECT_DEPS | OBJECT_DEPS for c in tok.children)
    ):
        return True
    return False


def contiguous(span) -> bool:
    return span.end - span.start == len(list(span))


def nlp_tag_sentence(nlp, sentence: str) -> str:
    """Return a lossless tagged version of a single sentence."""
    doc = nlp(sentence)
    if not doc:
        return sentence

    spans: List[Tuple[int, int, str]] = []

    def add_span(tok_or_span, label: str):
        if hasattr(tok_or_span, "start"):
            s, e = tok_or_span.start, tok_or_span.end - 1
        else:
            sub = list(tok_or_span.subtree)
            if not sub:
                return
            s, e = sub[0].i, sub[-1].i
            if max(x.i for x in sub) - min(x.i for x in sub) + 1 != len(sub):
                return
        spans.append((s, e, label))

    # Use all clause roots (including nested relative/adverbial clauses).
    clause_roots = [tok for tok in doc if tok.dep_.lower() == "root" or is_clause_token(tok)]
    for croot in clause_roots:
        # Clause span.
        sub = list(croot.subtree)
        if sub and (max(t.i for t in sub) - min(t.i for t in sub) + 1 == len(sub)):
            spans.append((sub[0].i, sub[-1].i, "CL"))
        for child in croot.children:
            if is_clause_token(child) or child.dep_.lower() == "conj" and (
                child.pos_ in {"VERB", "AUX"}
            ):
                continue
            label = role_for_child(child)
            if label is None:
                continue
            # Only tag contiguous subtrees; otherwise leave the surface raw.
            sub = list(child.subtree)
            if not sub:
                continue
            s, e = sub[0].i, sub[-1].i
            if max(t.i for t in sub) - min(t.i for t in sub) + 1 != len(sub):
                continue
            spans.append((s, e, label))
        # Core = clause root token.
        spans.append((croot.i, croot.i, "CORE"))

    # Make the interval family laminar: prefer longer spans, then earlier.
    spans = sorted(set(spans), key=lambda x: (-(x[1] - x[0]), x[0], x[2]))
    accepted: List[Tuple[int, int, str]] = []
    for s, e, label in spans:
        crossing = False
        for s2, e2, _ in accepted:
            if (s < s2 <= e < e2) or (s2 < s <= e2 < e):
                crossing = True
                break
        if not crossing:
            accepted.append((s, e, label))

    before = [[] for _ in doc]
    after = [[] for _ in doc]
    for s, e, label in accepted:
        before[s].append((e - s, "<" + label + ">"))
        after[e].append((e - s, "</" + label + ">"))
    for i in range(len(doc)):
        before[i].sort(key=lambda x: -x[0])
        after[i].sort(key=lambda x: x[0])

    out = []
    for i, tok in enumerate(doc):
        out.extend(tag for _, tag in before[i])
        out.append(tok.text)
        out.extend(tag for _, tag in after[i])
        out.append(tok.whitespace_)
    return "".join(out)


TAG_RE = re.compile(r"</?[A-Z_]+>")


def strip_tags(text: str) -> str:
    return TAG_RE.sub("", text)


def normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def count_tags(text: str) -> int:
    return len(TAG_RE.findall(text))


ALLOWED_OPEN = {"<" + t + ">" for t in TAG_NAMES}
ALLOWED_CLOSE = {"</" + t + ">" for t in TAG_NAMES}


def validate_tags(text: str) -> bool:
    """Return True iff tags are balanced and all tags are in the inventory."""
    stack = []
    for tag in TAG_RE.findall(text):
        if tag in ALLOWED_OPEN:
            stack.append(tag[1:-1])
        elif tag in ALLOWED_CLOSE:
            name = tag[2:-1]
            if not stack or stack[-1] != name:
                return False
            stack.pop()
        else:
            return False
    return not stack
