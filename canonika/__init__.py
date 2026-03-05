"""Canonika - SDK oficial para dados canonicos do Brasil."""

from canonika.client import Canonika
from canonika.errors import (
    CanonikaError,
    AuthenticationError,
    RateLimitError,
    NotFoundError,
    NetworkError,
)

__version__ = "0.1.0"
__all__ = [
    "Canonika",
    "CanonikaError",
    "AuthenticationError",
    "RateLimitError",
    "NotFoundError",
    "NetworkError",
]
