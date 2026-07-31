"""Unit tests for the Aurelium Nexus application entry point."""

import pytest

from aurelium_nexus.app import build_welcome_message


def test_build_welcome_message_returns_expected_message() -> None:
    """It should create the expected message for a valid product name."""
    result = build_welcome_message("Aurelium Nexus")

    assert result == "Aurelium Nexus: Azure AI engineering environment is ready."


def test_build_welcome_message_strips_surrounding_whitespace() -> None:
    """It should remove surrounding whitespace from the product name."""
    result = build_welcome_message("  Aurelium Nexus  ")

    assert result == "Aurelium Nexus: Azure AI engineering environment is ready."


def test_build_welcome_message_rejects_empty_name() -> None:
    """It should reject an empty or whitespace-only product name."""
    with pytest.raises(ValueError, match="Product name must not be empty"):
        build_welcome_message("   ")
