import pytest

from similaritychecker import SimilarityChecker

@pytest.mark.parametrize('a,b,expected',[('asd', 'dsa', 60), ("a", "bb", 0), ("aaabb", "baa", 20), ('aa', 'aae', 30)])
def test_get_length_score(a, b, expected):
    sc = SimilarityChecker()
    assert sc.get_length_score(a, b) == expected

@pytest.mark.parametrize('a,b,expected',[('asd', 'dsa', 40), ("a", "bb", 0), ("aaabb", "baa", 40), ('aa', 'aae', 20)])
def test_get_length_score(a, b, expected):
    sc = SimilarityChecker()
    assert sc.get_alpha_score(a, b) == expected