# Copyright 2026 Terradue
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Generated PySTAC extension. Edit the source schema and regenerate to update."""

from __future__ import annotations

from typing import (
    Any,
    Generic,
    Literal,
    TypeVar,
    cast,
)

from pystac.extensions.base import (
    ExtensionManagementMixin,
    PropertiesExtension,
    SummariesExtension,
)

import pystac

SCHEMA_URI = "https://terradue.github.io/stac-extensions-disaster/v1.1.0/schema.json"
FIELD_TARGETS = {
    "disaster:activation_id": ["collection", "item", "summary"],
    "disaster:activation_status": ["collection", "item", "summary"],
    "disaster:call_ids": ["collection", "item", "summary"],
    "disaster:class": ["collection", "item", "summary"],
    "disaster:country": ["collection", "item", "summary"],
    "disaster:disaster:resolution_class": ["summary"],
    "disaster:regions": ["collection", "item", "summary"],
    "disaster:resolution_class": ["collection", "item"],
    "disaster:types": ["collection", "item", "summary"],
}
FIELD_NAMES = {
    "activation_id": "disaster:activation_id",
    "activation_status": "disaster:activation_status",
    "call_ids": "disaster:call_ids",
    "class_": "disaster:class",
    "country": "disaster:country",
    "disaster_resolution_class": "disaster:disaster:resolution_class",
    "regions": "disaster:regions",
    "resolution_class": "disaster:resolution_class",
    "types": "disaster:types",
}
TARGETS = ["collection", "item", "summary"]
T = TypeVar("T", bound="pystac.Collection | pystac.Item")


def _target_for(obj: object) -> str:
    """Identify supported STAC targets, checking Collection before its Catalog base."""
    target_types = (
        (pystac.Collection, "collection"),
        (pystac.Catalog, "catalog"),
        (pystac.Item, "item"),
        (pystac.Asset, "asset"),
        (pystac.ItemAssetDefinition, "item_asset"),
        (pystac.Link, "link"),
    )
    for object_type, target in target_types:
        if isinstance(obj, object_type):
            if target not in TARGETS:
                break
            return target
    raise pystac.ExtensionTypeError(f"Unsupported extension target: {type(obj).__name__}")


def _encode(value: Any) -> Any:
    """Convert generated objects at any depth into plain JSON containers."""
    if isinstance(value, dict):
        return {key: _encode(child) for key, child in value.items()}
    if isinstance(value, (list, tuple)):
        return [_encode(child) for child in value]
    return value


class DisasterCharterExtension(
    PropertiesExtension,
    ExtensionManagementMixin[pystac.Item | pystac.Collection | pystac.Catalog],
    Generic[T],
):
    """Typed property wrapper; use ext() to check/register the extension.

    Setters preserve JSON representations, including date/time strings and nested
    dictionaries. None removes a property; set_null() explicitly writes JSON null.
    Validate the owning STAC object to enforce full schema constraints.
    """

    def __init__(self, obj: T, target: str) -> None:
        """Bind a schema-supported STAC object's metadata for live updates."""
        self.obj: T = obj
        self._target = target
        self.additional_read_properties: list[dict[str, Any]] | None = None
        if isinstance(obj, (pystac.Item, pystac.ItemAssetDefinition)):
            self.properties = obj.properties
        else:
            self.properties = obj.extra_fields

    @classmethod
    def get_schema_uri(cls) -> str:
        """The canonical schema identifier used for extension registration."""
        return SCHEMA_URI

    @classmethod
    def has_extension(cls, obj: pystac.STACObject) -> bool:
        """Check this exact schema version; migrations are not generated."""
        return SCHEMA_URI in (obj.stac_extensions or [])

    @classmethod
    def ext(cls, obj: T, add_if_missing: bool = False) -> DisasterCharterExtension[T]:
        """Wrap a schema-supported object and optionally register its extension."""
        target = _target_for(obj)
        cls.ensure_has_extension(obj, add_if_missing)
        return cls(obj, target)

    def _check_field(self, key: str) -> None:
        if self._target not in FIELD_TARGETS[key]:
            raise pystac.ExtensionTypeError(f"{key} does not apply to {self._target}")

    def clear(self, name: str) -> None:
        """Remove a field using its generated Python attribute name."""
        key = FIELD_NAMES[name]
        self._check_field(key)
        self.properties.pop(key, None)

    def set_null(self, name: str) -> None:
        """Write explicit JSON null; schema validation checks whether it is permitted."""
        key = FIELD_NAMES[name]
        self._check_field(key)
        self._set_property(key, None, pop_if_none=False)

    def apply(self, **values: Any) -> None:
        """Update only supplied fields; omitted fields are preserved.

        Keys are generated Python attribute names. Unknown or inapplicable fields
        are rejected before mutation. Validate the STAC object to check values afterwards.
        """
        for name in values:
            if name not in FIELD_NAMES:
                raise TypeError(f"Unknown extension field: {name}")
            self._check_field(FIELD_NAMES[name])
        for name, value in values.items():
            setattr(self, name, value)

    @property
    def activation_id(self) -> int | None:
        "disaster:activation_id"
        self._check_field("disaster:activation_id")
        if "disaster:activation_id" in self.properties:
            return cast("int | None", self.properties["disaster:activation_id"])
        return cast("int | None", self._get_property("disaster:activation_id", object))

    @activation_id.setter
    def activation_id(self, value: int | None) -> None:
        self._check_field("disaster:activation_id")
        self._set_property("disaster:activation_id", _encode(value))

    @property
    def activation_status(self) -> Literal["open", "closed", "archived"] | None:
        "disaster:activation_status"
        self._check_field("disaster:activation_status")
        if "disaster:activation_status" in self.properties:
            return cast(
                "Literal['open', 'closed', 'archived'] | None",
                self.properties["disaster:activation_status"],
            )
        return cast(
            "Literal['open', 'closed', 'archived'] | None",
            self._get_property("disaster:activation_status", object),
        )

    @activation_status.setter
    def activation_status(self, value: Literal["open", "closed", "archived"] | None) -> None:
        self._check_field("disaster:activation_status")
        self._set_property("disaster:activation_status", _encode(value))

    @property
    def call_ids(self) -> list[int] | None:
        "disaster:call_ids"
        self._check_field("disaster:call_ids")
        if "disaster:call_ids" in self.properties:
            return cast("list[int] | None", self.properties["disaster:call_ids"])
        return cast("list[int] | None", self._get_property("disaster:call_ids", object))

    @call_ids.setter
    def call_ids(self, value: list[int] | None) -> None:
        self._check_field("disaster:call_ids")
        self._set_property("disaster:call_ids", _encode(value))

    @property
    def class_(self) -> Literal["activation", "area", "acquisition", "vap"] | None:
        "disaster:class"
        self._check_field("disaster:class")
        if "disaster:class" in self.properties:
            return cast(
                "Literal['activation', 'area', 'acquisition', 'vap'] | None",
                self.properties["disaster:class"],
            )
        return cast(
            "Literal['activation', 'area', 'acquisition', 'vap'] | None",
            self._get_property("disaster:class", object),
        )

    @class_.setter
    def class_(self, value: Literal["activation", "area", "acquisition", "vap"] | None) -> None:
        self._check_field("disaster:class")
        self._set_property("disaster:class", _encode(value))

    @property
    def country(self) -> str | None:
        "disaster:country"
        self._check_field("disaster:country")
        if "disaster:country" in self.properties:
            return cast("str | None", self.properties["disaster:country"])
        return cast("str | None", self._get_property("disaster:country", object))

    @country.setter
    def country(self, value: str | None) -> None:
        self._check_field("disaster:country")
        self._set_property("disaster:country", _encode(value))

    @property
    def disaster_resolution_class(self) -> Any | None:
        "disaster:disaster:resolution_class"
        self._check_field("disaster:disaster:resolution_class")
        if "disaster:disaster:resolution_class" in self.properties:
            return self.properties["disaster:disaster:resolution_class"]
        return self._get_property("disaster:disaster:resolution_class", object)

    @disaster_resolution_class.setter
    def disaster_resolution_class(self, value: Any | None) -> None:
        self._check_field("disaster:disaster:resolution_class")
        self._set_property("disaster:disaster:resolution_class", _encode(value))

    @property
    def regions(self) -> list[str] | None:
        "disaster:regions"
        self._check_field("disaster:regions")
        if "disaster:regions" in self.properties:
            return cast("list[str] | None", self.properties["disaster:regions"])
        return cast("list[str] | None", self._get_property("disaster:regions", object))

    @regions.setter
    def regions(self, value: list[str] | None) -> None:
        self._check_field("disaster:regions")
        self._set_property("disaster:regions", _encode(value))

    @property
    def resolution_class(self) -> Literal["VLR", "LR", "MR", "HR", "VHR"] | None:
        "disaster:resolution_class"
        self._check_field("disaster:resolution_class")
        if "disaster:resolution_class" in self.properties:
            return cast(
                "Literal['VLR', 'LR', 'MR', 'HR', 'VHR'] | None",
                self.properties["disaster:resolution_class"],
            )
        return cast(
            "Literal['VLR', 'LR', 'MR', 'HR', 'VHR'] | None",
            self._get_property("disaster:resolution_class", object),
        )

    @resolution_class.setter
    def resolution_class(self, value: Literal["VLR", "LR", "MR", "HR", "VHR"] | None) -> None:
        self._check_field("disaster:resolution_class")
        self._set_property("disaster:resolution_class", _encode(value))

    @property
    def types(
        self,
    ) -> (
        list[
            Literal[
                "flood",
                "fire",
                "earthquake",
                "volcano",
                "storm_hurricane_rural",
                "storm_hurricane_urban",
                "flood_large",
                "flood_flash",
                "cyclone",
                "tsunami",
                "snow_hazard",
                "landslide",
                "ice",
                "oil_spill",
                "other",
            ]
            | Literal[
                "fire",
                "earthquake",
                "volcano",
                "storm_hurricane",
                "flood",
                "cyclone",
                "tsunami",
                "snow_hazard",
                "landslide",
                "ice",
                "oil_spill",
                "explosive_event",
                "other",
            ]
        ]
        | None
    ):
        "disaster:types"
        self._check_field("disaster:types")
        if "disaster:types" in self.properties:
            return cast(
                "list[Literal['flood', 'fire', 'earthquake', 'volcano', 'storm_hurricane_rural', 'storm_hurricane_urban', 'flood_large', 'flood_flash', 'cyclone', 'tsunami', 'snow_hazard', 'landslide', 'ice', 'oil_spill', 'other'] | Literal['fire', 'earthquake', 'volcano', 'storm_hurricane', 'flood', 'cyclone', 'tsunami', 'snow_hazard', 'landslide', 'ice', 'oil_spill', 'explosive_event', 'other']] | None",
                self.properties["disaster:types"],
            )
        return cast(
            "list[Literal['flood', 'fire', 'earthquake', 'volcano', 'storm_hurricane_rural', 'storm_hurricane_urban', 'flood_large', 'flood_flash', 'cyclone', 'tsunami', 'snow_hazard', 'landslide', 'ice', 'oil_spill', 'other'] | Literal['fire', 'earthquake', 'volcano', 'storm_hurricane', 'flood', 'cyclone', 'tsunami', 'snow_hazard', 'landslide', 'ice', 'oil_spill', 'explosive_event', 'other']] | None",
            self._get_property("disaster:types", object),
        )

    @types.setter
    def types(
        self,
        value: list[
            Literal[
                "flood",
                "fire",
                "earthquake",
                "volcano",
                "storm_hurricane_rural",
                "storm_hurricane_urban",
                "flood_large",
                "flood_flash",
                "cyclone",
                "tsunami",
                "snow_hazard",
                "landslide",
                "ice",
                "oil_spill",
                "other",
            ]
            | Literal[
                "fire",
                "earthquake",
                "volcano",
                "storm_hurricane",
                "flood",
                "cyclone",
                "tsunami",
                "snow_hazard",
                "landslide",
                "ice",
                "oil_spill",
                "explosive_event",
                "other",
            ]
        ]
        | None,
    ) -> None:
        self._check_field("disaster:types")
        self._set_property("disaster:types", _encode(value))

    @classmethod
    def summaries(
        cls, obj: pystac.Collection, add_if_missing: bool = False
    ) -> SummariesDisasterCharterExtension:
        """Wrap schema-declared Collection summaries and optionally register the extension."""
        if not isinstance(obj, pystac.Collection):
            raise pystac.ExtensionTypeError("Summaries require a Collection")
        cls.ensure_has_extension(obj, add_if_missing)
        return SummariesDisasterCharterExtension(obj)


class SummariesDisasterCharterExtension(SummariesExtension):
    """Collection summaries; ranges, lists and JSON Schema objects are preserved."""

    @property
    def activation_id(self) -> list[Any] | pystac.RangeSummary[Any] | dict[str, Any] | None:
        value = self.summaries.to_dict().get("disaster:activation_id")
        if isinstance(value, dict) and "minimum" in value and "maximum" in value:
            return self.summaries.get_range("disaster:activation_id")
        return value

    @activation_id.setter
    def activation_id(
        self, value: list[Any] | pystac.RangeSummary[Any] | dict[str, Any] | None
    ) -> None:
        self.summaries.remove("disaster:activation_id")
        self._set_summary("disaster:activation_id", value)

    @property
    def activation_status(self) -> list[Any] | pystac.RangeSummary[Any] | dict[str, Any] | None:
        value = self.summaries.to_dict().get("disaster:activation_status")
        if isinstance(value, dict) and "minimum" in value and "maximum" in value:
            return self.summaries.get_range("disaster:activation_status")
        return value

    @activation_status.setter
    def activation_status(
        self, value: list[Any] | pystac.RangeSummary[Any] | dict[str, Any] | None
    ) -> None:
        self.summaries.remove("disaster:activation_status")
        self._set_summary("disaster:activation_status", value)

    @property
    def call_ids(self) -> list[Any] | pystac.RangeSummary[Any] | dict[str, Any] | None:
        value = self.summaries.to_dict().get("disaster:call_ids")
        if isinstance(value, dict) and "minimum" in value and "maximum" in value:
            return self.summaries.get_range("disaster:call_ids")
        return value

    @call_ids.setter
    def call_ids(self, value: list[Any] | pystac.RangeSummary[Any] | dict[str, Any] | None) -> None:
        self.summaries.remove("disaster:call_ids")
        self._set_summary("disaster:call_ids", value)

    @property
    def class_(self) -> list[Any] | pystac.RangeSummary[Any] | dict[str, Any] | None:
        value = self.summaries.to_dict().get("disaster:class")
        if isinstance(value, dict) and "minimum" in value and "maximum" in value:
            return self.summaries.get_range("disaster:class")
        return value

    @class_.setter
    def class_(self, value: list[Any] | pystac.RangeSummary[Any] | dict[str, Any] | None) -> None:
        self.summaries.remove("disaster:class")
        self._set_summary("disaster:class", value)

    @property
    def country(self) -> list[Any] | pystac.RangeSummary[Any] | dict[str, Any] | None:
        value = self.summaries.to_dict().get("disaster:country")
        if isinstance(value, dict) and "minimum" in value and "maximum" in value:
            return self.summaries.get_range("disaster:country")
        return value

    @country.setter
    def country(self, value: list[Any] | pystac.RangeSummary[Any] | dict[str, Any] | None) -> None:
        self.summaries.remove("disaster:country")
        self._set_summary("disaster:country", value)

    @property
    def disaster_resolution_class(
        self,
    ) -> list[Any] | pystac.RangeSummary[Any] | dict[str, Any] | None:
        value = self.summaries.to_dict().get("disaster:disaster:resolution_class")
        if isinstance(value, dict) and "minimum" in value and "maximum" in value:
            return self.summaries.get_range("disaster:disaster:resolution_class")
        return value

    @disaster_resolution_class.setter
    def disaster_resolution_class(
        self, value: list[Any] | pystac.RangeSummary[Any] | dict[str, Any] | None
    ) -> None:
        self.summaries.remove("disaster:disaster:resolution_class")
        self._set_summary("disaster:disaster:resolution_class", value)

    @property
    def regions(self) -> list[Any] | pystac.RangeSummary[Any] | dict[str, Any] | None:
        value = self.summaries.to_dict().get("disaster:regions")
        if isinstance(value, dict) and "minimum" in value and "maximum" in value:
            return self.summaries.get_range("disaster:regions")
        return value

    @regions.setter
    def regions(self, value: list[Any] | pystac.RangeSummary[Any] | dict[str, Any] | None) -> None:
        self.summaries.remove("disaster:regions")
        self._set_summary("disaster:regions", value)

    @property
    def types(self) -> list[Any] | pystac.RangeSummary[Any] | dict[str, Any] | None:
        value = self.summaries.to_dict().get("disaster:types")
        if isinstance(value, dict) and "minimum" in value and "maximum" in value:
            return self.summaries.get_range("disaster:types")
        return value

    @types.setter
    def types(self, value: list[Any] | pystac.RangeSummary[Any] | dict[str, Any] | None) -> None:
        self.summaries.remove("disaster:types")
        self._set_summary("disaster:types", value)
