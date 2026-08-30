"""Small protocols used by the representation-independent kernel."""

from __future__ import annotations

from typing import Any, Generic, Mapping, Protocol, TypeVar


ElementT = TypeVar("ElementT")


class GroupModel(Protocol[ElementT]):
    """Operations and a deterministic codec for one exact group model."""

    def identity(self) -> ElementT:
        """Return the identity element."""

    def multiply(self, left: ElementT, right: ElementT) -> ElementT:
        """Return ``left * right`` in displayed factor order."""

    def inverse(self, element: ElementT) -> ElementT:
        """Return the group inverse."""

    def equal(self, left: ElementT, right: ElementT) -> bool:
        """Decide equality exactly."""

    def encode(self, element: ElementT) -> Any:
        """Encode an element as JSON-compatible data."""

    def decode(self, data: Any) -> ElementT:
        """Decode an element, rejecting malformed input."""

    def format(self, element: ElementT) -> str:
        """Return a stable human-readable form."""

    def descriptor(self) -> Mapping[str, Any]:
        """Describe the model and its convention in JSON-compatible data."""


class RelationRegistry(Protocol, Generic[ElementT]):
    """Whitelist and independently check named equal-element substitutions."""

    def verify(
        self,
        name: str,
        left: ElementT,
        right: ElementT,
        parameters: Mapping[str, Any],
        model: GroupModel[ElementT],
    ) -> bool:
        """Return true only for a registered, correctly instantiated relation."""


class BlockRelationRegistry(Protocol, Generic[ElementT]):
    """Whitelist named substitutions between ordered factor blocks."""

    def verify(
        self,
        name: str,
        left: tuple[ElementT, ...],
        right: tuple[ElementT, ...],
        parameters: Mapping[str, Any],
        model: GroupModel[ElementT],
    ) -> bool:
        """Return true only for a registered, correctly instantiated block relation."""
