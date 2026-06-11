from calculator import add


def test_add_returns_sum_of_two_positive_numbers():
    assert add(2, 3) == 5
