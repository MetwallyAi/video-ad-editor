import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from caption_lint import lint

def test_clean_arabic():
    e, w, r = lint([{"w": "مرحبا", "s": 0, "e": 0.5}, {"w": "بالعالم", "s": 0.5, "e": 1.1}])
    assert e == [] and r == 1.0

def test_overlap_and_bad_timing():
    e, _, _ = lint([{"w": "أهلا", "s": 0, "e": 1}, {"w": "وسهلا", "s": 0.5, "e": 0.4}])
    assert len(e) == 2

def test_long_word_warns():
    _, w, _ = lint([{"w": "كلمةطويلةجداللعرضعلىالشاشة", "s": 0, "e": 2}])
    assert any("chars" in x for x in w)
