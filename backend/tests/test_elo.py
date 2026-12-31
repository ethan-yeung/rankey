from elo import calculate_new_ratings


def test_equal_ratings_move_16_points():
    new_winner, new_loser = calculate_new_ratings(1500, 1500)
    assert new_winner == 1516
    assert new_loser == 1484


def test_surprise_win_moves_more_points():
    new_winner, new_loser = calculate_new_ratings(1500, 1700)
    assert new_winner - 1500 > 16


def test_expected_win_moves_fewer_points():
    new_winner, new_loser = calculate_new_ratings(1700, 1500)
    assert new_winner - 1700 < 16