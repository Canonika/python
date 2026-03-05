"""Tests for the Canonika client."""

import pytest
from canonika import Canonika, AuthenticationError, CanonikaError


def test_requires_api_key():
    with pytest.raises(ValueError, match="API key"):
        Canonika("")


def test_creates_all_domains():
    cnk = Canonika("cnk_test")
    assert cnk.companies is not None
    assert cnk.addresses is not None
    assert cnk.products is not None
    assert cnk.occupations is not None
    assert cnk.banks is not None
    assert cnk.fiscal is not None
    cnk.close()


def test_context_manager():
    with Canonika("cnk_test") as cnk:
        assert cnk.companies is not None
