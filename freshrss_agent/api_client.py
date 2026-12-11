#!/usr/bin/python
"""Facade re-export of the modular api/ sub-package (backward compatibility)."""

from .api import (
    ApiClientSystem,
    FreshRSSApi,
    FreshRSSClientBase,
    ReaderMixin,
    SubscriptionsMixin,
)

__all__ = [
    "FreshRSSApi",
    "FreshRSSClientBase",
    "ReaderMixin",
    "SubscriptionsMixin",
    "ApiClientSystem",
]
