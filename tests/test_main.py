from fastapi.testclient import TestClient

from main import MAX_SETS, application

client = TestClient(application)


def parse(numbers: str) -> list[int]:
    return [int(n) for n in numbers.strip("[]").split()]


def test_single_set_is_six_sorted_unique_numbers():
    numbers = parse(client.get("/").json())
    assert len(numbers) == 6
    assert numbers == sorted(set(numbers))
    assert all(1 <= n <= 45 for n in numbers)


def test_multiple_sets():
    body = client.get("/5").json()
    assert list(body) == ["1", "2", "3", "4", "5"]


def test_count_is_bounded():
    assert client.get("/0").status_code == 422
    assert client.get(f"/{MAX_SETS + 1}").status_code == 422
