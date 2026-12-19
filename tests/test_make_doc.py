from helpers import make_doc

MIT_DEM_KIND = [
    # word    lemma   pos     dep     head  morph
    ("mit",   "mit",  "ADP",  "ROOT", 0,    ""),
    ("dem",   "der",  "DET",  "nk",   2,    "Case=Dat|Gender=Neut|Number=Sing"),
    ("Kind",  "Kind", "NOUN", "nk",   0,    "Case=Dat|Gender=Neut|Number=Sing"),
]


def test_make_doc_reads_back_like_a_parse():
    doc = make_doc(MIT_DEM_KIND)

    assert [t.text for t in doc] == ["mit", "dem", "Kind"]
    assert [t.lemma_ for t in doc] == ["mit", "der", "Kind"]
    assert [t.pos_ for t in doc] == ["ADP", "DET", "NOUN"]
    assert [t.dep_ for t in doc] == ["ROOT", "nk", "nk"]
    assert [t.head.i for t in doc] == [0, 2, 0]
    assert doc[0].morph.to_dict() == {}
    assert doc[1].morph.to_dict() == {"Case": "Dat", "Gender": "Neut", "Number": "Sing"}


def test_make_doc_marks_the_sentence_start():
    doc = make_doc(MIT_DEM_KIND)

    assert [t.is_sent_start for t in doc] == [True, False, False]
    assert [s.text.split() for s in doc.sents] == [["mit", "dem", "Kind"]]
