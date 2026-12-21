<!--
Copyright 2026 Terradue

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-->

# API reference

Import the extension from `pystac.extensions.disaster`:

```python
from pystac.extensions.disaster import (
    DisasterCharterExtension,
    SummariesDisasterCharterExtension,
)
```

## Registration and targets

`DisasterCharterExtension.ext(item_or_collection, add_if_missing=True)` registers
this schema URI in the object's `stac_extensions`:

```text
https://terradue.github.io/stac-extensions-disaster/v1.1.0/schema.json
```

By default, `add_if_missing=False`: an unregistered object raises
`pystac.ExtensionNotImplemented`. Unsupported targets, including Catalogs,
Assets, and Links, raise `pystac.ExtensionTypeError`.
`has_extension()` checks the exact schema URI; it does not migrate other versions.

Use `DisasterCharterExtension.summaries(collection, add_if_missing=True)` for
Collection summaries. This returns `SummariesDisasterCharterExtension`.

## Item and Collection fields

All getters below return `None` when absent; assigning `None` removes the field.
The listed values describe the generated Python interface. Full schema
constraints are enforced by validating the owning STAC object.

| Python attribute | STAC field | Values |
| --- | --- | --- |
| `activation_id` | `disaster:activation_id` | Integer |
| `activation_status` | `disaster:activation_status` | `open`, `closed`, `archived` |
| `call_ids` | `disaster:call_ids` | List of integers |
| `class_` | `disaster:class` | `activation`, `area`, `acquisition`, `vap` |
| `country` | `disaster:country` | String |
| `regions` | `disaster:regions` | List of strings |
| `resolution_class` | `disaster:resolution_class` | `VLR`, `LR`, `MR`, `HR`, `VHR` |
| `types` | `disaster:types` | List of disaster types below |

For new records, use `flood`, `fire`, `earthquake`, `volcano`, `storm_hurricane`,
`cyclone`, `tsunami`, `snow_hazard`, `landslide`, `ice`, `oil_spill`,
`explosive_event` or `other`.

Version 1.1.0 still accepts `storm_hurricane_rural` and `storm_hurricane_urban`
as deprecated variants of `storm_hurricane`, and `flood_large` and `flood_flash`
as deprecated variants of `flood`. The accessor preserves these values.

Collection summaries expose the same attribute names except `resolution_class`:
the current generated interface uses `disaster_resolution_class` and the key
`disaster:disaster:resolution_class`. That field is summary-only; accessing it
through the Item or Collection property wrapper raises `pystac.ExtensionTypeError`.

## Property wrapper

::: disaster.DisasterCharterExtension

## Summary wrapper

::: disaster.SummariesDisasterCharterExtension
