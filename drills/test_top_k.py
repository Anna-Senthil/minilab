from drills.top_k import top_k


def test_largest_first():
    assert top_k([3, 9, 1, 7], 2) == [1, 3]


def test_ties_lower_index_first():
    assert top_k([5, 2, 5, 1], 2) == [0, 2]


def test_k_larger_than_list():
    assert top_k([4, 8], 5) == [1, 0]
