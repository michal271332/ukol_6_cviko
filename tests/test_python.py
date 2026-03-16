from ukol_cil3fce import has_intersection


def test_has_intersection_basic():
    result = has_intersection([0, 0, 2], [0, 3, 1])
    assert result == (True, 1)

from ukol_cil3fce import radius_sum


def test_radius_sum_basic():
    assert radius_sum(2, 3) == 5


