def test_vote_updates_ratings(client):
    vote = {"winner_piece_id": 1, "loser_piece_id": 2, "vote_type": "player"}
    response = client.post("/vote", json=vote)
    assert response.status_code == 200
    assert response.json()["winner"]["elo"] == 1516
    assert response.json()["loser"]["elo"] == 1484


def test_same_pair_twice_is_blocked(client):
    vote = {"winner_piece_id": 1, "loser_piece_id": 2, "vote_type": "player"}
    client.post("/vote", json=vote)
    response = client.post("/vote", json=vote)
    assert response.status_code == 429


def test_piece_cannot_beat_itself(client):
    vote = {"winner_piece_id": 1, "loser_piece_id": 1, "vote_type": "player"}
    response = client.post("/vote", json=vote)
    assert response.status_code == 400