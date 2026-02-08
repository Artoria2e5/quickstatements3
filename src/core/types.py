"""
Represention of some Wikidata JSON types as TypedDicts
"""

from typing import Optional, TypedDict, Literal, Union

class _GlobeCoordinateValue(TypedDict):
    latitude: float
    longitude: float
    precision: float
    globe: str


class GlobeCoordinate(TypedDict):
    type: Literal["globecoordinate"]
    value: _GlobeCoordinateValue


class _TimeValue(TypedDict):
    time: str
    precision: int
    calendarmodel: str


class Time(TypedDict):
    type: Literal["time"]
    value: _TimeValue


class _MonolingualTextValue(TypedDict):
    language: str
    text: str


class MonolingualText(TypedDict):
    type: Literal["monolingualtext"]
    value: _MonolingualTextValue


class _QuantityValue(TypedDict):
    amount: str
    unit: str
    lowerBound: Optional[str]
    upperBound: Optional[str]


class Quantity(TypedDict):
    type: Literal["quantity"]
    value: _QuantityValue

class SomeValue(TypedDict):
    type: Literal["somevalue"]
    value: Literal["somevalue"]

class NoValue(TypedDict):
    type: Literal["novalue"]
    value: Literal["novalue"]


class _PropertyId(str):
    pass

class _SourceId(str):
    pass

class _LexemeId(str):
    pass

class _FormId(str):
    pass

class _SenseId(str):
    pass

class _ItemId(str):
    pass


_EntityIdValue = Union[
    _ItemId,
    _PropertyId,
    _LexemeId,
    _FormId,
    _SenseId,
    _SourceId,
]

class LabelKey(str):
    pass

class AliasKey(str):
    pass

class DescriptionKey(str):
    pass

class SitelinkKey(str):
    pass

StatementRank = Literal["Rpreferred", "Rnormal", "Rdeprecated", "R+", "R0", "R-"]

# Things that get their own page
EntityType = Literal[
    "item",
    "property",
    "lexeme",
    "form",
    "sense",
]

# Things that are attached to a page
AttachmentType = EntityType | Literal[
    "alias",
    "description",
    "label",
    "sitelink",
]


class EntityId(TypedDict):
    type: Literal["wikibase-entityid"]
    value: Literal["LAST"] | _EntityIdValue


class String(TypedDict):
    type: Literal["string"]
    value: str

WDValue = Union[EntityId, String, MonolingualText, Time, GlobeCoordinate, Quantity, SomeValue, NoValue]

class _WhateverAnEntityIs(TypedDict):
    type: Optional[EntityType]
    id: _EntityIdValue

class Aliases(TypedDict):
    type: Literal["aliases"]
    value: list[str]

class PropertyEntry(TypedDict):
    property: _PropertyId
    value: WDValue


class WDCommand(TypedDict):
    """
    Describes the common structure of a v1.py or csv.py command...
    they actually vary a little. Which is odd since they should be both
    feeding BatchCommand(..., json=HERE).

    The idea is that I first describe a very lax structure that mentions
    every key. Then I chop it down into common sub-structures and specialized
    parts, do all the inheritance stuff.

    This is supposed to be in service of figuring out the feature gap between
    v1 and csv...
    """
    action: Literal["add", "remove", "set", "force-add"]
    what: Literal[
        "statement",
        "label",
        "description",
        "alias",
        "sitelink",
        "qualifier",
        "reference"]

    # Target entity, appears most of the time
    item: _EntityIdValue

    # Appears when create or merge
    type: Optional[EntityType]

    # Appears when: what is "statement", "qualifier" or "reference"
    item1: Optional[_EntityIdValue]
    item2: Optional[_EntityIdValue]

    # Appears when: what is "statement" or "qualifier"
    property: Optional[str]
    rank: Optional[StatementRank]

    # Appears in V1 parse_create_property. Must be one of `CREATE_PROPERTY_ALLOWED_DATATYPES`
    data: Optional[str]

    # Appears when: what is "statement", "qualifier", "reference" | "alias"
    value: Optional[WDValue] | Aliases

    # Optional edit summary
    summary: Optional[str]

    # Appears when: what is one of [label, description, alias]
    language: Optional[str]
    # Appears when: what is "sitelink"
    site: Optional[str]

    # Seen with removal, a UUID deal
    id: Optional[str]

    # Appears when: what is "statement", action is add or remove
    entity: Optional[_WhateverAnEntityIs]

    # Attached to statement set/add
    references: Optional[list[PropertyEntry]]
    qualifiers: Optional[list[PropertyEntry]]


