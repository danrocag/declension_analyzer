"""Rules read the parse only through the query module, so that every Premise is recorded (ADR 0001)."""
import ast
from pathlib import Path

import declension_analyzer.rules

RULES_DIR = Path(declension_analyzer.rules.__file__).parent
#: Token attributes a Rule must not read itself. The first four are named in the spec. The others are
#: their integer twins, the observed form, and the routes into the tree and the sentence.
FORBIDDEN = {
    "morph", "dep_", "lemma_", "head",
    "dep", "lemma", "pos", "pos_", "tag", "tag_",
    "text", "orth_", "lower_", "norm_", "is_sent_start",
    "children", "ancestors", "subtree", "lefts", "rights", "nbor", "sent",
}  # fmt: skip


def forbidden_reads(source: str) -> list[str]:
    """The forbidden attribute reads in source, as "line: .attribute". The queries (parse.lemma) are allowed."""
    return sorted(
        f"{node.lineno}: .{node.attr}"
        for node in ast.walk(ast.parse(source))
        if isinstance(node, ast.Attribute)
        and node.attr in FORBIDDEN
        and not (isinstance(node.value, ast.Name) and node.value.id == "parse")
    )


def test_the_check_finds_a_rule_that_reads_the_parse_itself():
    source = "def kasus(q, ctx):\n    noun = ctx.doc[q.tok]\n    return noun.morph.get('Case'), noun.head.dep_\n"

    assert forbidden_reads(source) == ["3: .dep_", "3: .head", "3: .morph"]


def test_the_check_allows_the_queries():
    assert forbidden_reads("lemma = ctx.fact(parse.lemma(art))\n") == []


def test_no_module_under_rules_reads_the_parse_itself():
    modules = sorted(RULES_DIR.rglob("*.py"))
    assert {m.name for m in modules} >= {"__init__.py", "phrase.py", "artikelwort.py", "tables.py"}

    reads = {m.name: forbidden_reads(m.read_text()) for m in modules}

    assert {name: found for name, found in reads.items() if found} == {}
