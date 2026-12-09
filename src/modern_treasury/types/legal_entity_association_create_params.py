# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional
from typing_extensions import Literal, Required, TypedDict

__all__ = ["LegalEntityAssociationCreateParams"]


class LegalEntityAssociationCreateParams(TypedDict, total=False):
    parent_legal_entity_id: Required[str]
    """The ID of the parent legal entity. This must be a business legal entity."""

    relationship_types: Required[List[Literal["authorized_signer", "beneficial_owner", "control_person"]]]

    child_legal_entity: "ChildLegalEntityCreate"
    """A new individual legal entity to create inline.

    Do not include associations under the child.
    """

    child_legal_entity_id: str
    """The ID of an existing individual legal entity."""

    ownership_percentage: Optional[int]
    """The child entity's ownership percentage iff they are a beneficial owner."""

    title: Optional[str]
    """The job title of the child entity at the parent entity."""


from .shared_params.child_legal_entity_create import ChildLegalEntityCreate
