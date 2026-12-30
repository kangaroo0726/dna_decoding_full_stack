import pytest

from api.database import _normalize_database_url


@pytest.mark.parametrize(
    ("url", "expected"),
    [
        ("postgres://user:pass@host/db", "postgresql+psycopg://user:pass@host/db"),
        ("postgresql://user:pass@host/db", "postgresql+psycopg://user:pass@host/db"),
        ("postgresql+psycopg://user:pass@host/db", "postgresql+psycopg://user:pass@host/db"),
    ],
)
def test_database_url_uses_psycopg3_driver(url, expected):
    assert _normalize_database_url(url) == expected
