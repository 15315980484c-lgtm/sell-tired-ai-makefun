"""Tests for the sell-tired-ai entry."""

from main import ENTRY, entry_length


def test_entry_length_within_limit() -> None:
    assert 1 <= len(ENTRY) <= 1000
    assert entry_length() == len(ENTRY)


def test_entry_mentions_gus() -> None:
    assert "Gus" in ENTRY


if __name__ == "__main__":
    test_entry_length_within_limit()
    test_entry_mentions_gus()
    print("all tests passed")
