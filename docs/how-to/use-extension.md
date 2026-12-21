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

# Manage disaster metadata

## Update or remove Item fields

Continue with the `item` created in [First steps](../tutorials/first-steps.md):

```python
from pystac.extensions.disaster import DisasterCharterExtension

disaster = DisasterCharterExtension.ext(item)
disaster.apply(activation_status="closed", country="Italy", regions=["Emilia-Romagna"])
disaster.resolution_class = "HR"
assert disaster.activation_id == 123

disaster.country = None
assert "disaster:country" not in item.properties

disaster.clear("regions")
assert "disaster:regions" not in item.properties
```

`apply()` accepts Python attribute names, including `class_`, and preserves
omitted fields. Unknown names raise `TypeError`; fields unsupported on the
object raise `pystac.ExtensionTypeError`. These name and target checks happen
before any supplied fields are updated.

Assigning `None` or calling `clear()` removes a field. To explicitly store JSON
null, use `disaster.set_null("country")`. This does not establish that null is
valid under the schema. `clear()` and `set_null()` raise `KeyError` for unknown
attribute names.

## Add Collection metadata and summaries

```python
from datetime import UTC, datetime

import pystac
from pystac.extensions.disaster import DisasterCharterExtension

collection = pystac.Collection(
    id="disaster-activations",
    description="Disaster Charter activations",
    extent=pystac.Extent(
        pystac.SpatialExtent([[-180, -90, 180, 90]]),
        pystac.TemporalExtent([[datetime(2026, 1, 1, tzinfo=UTC), None]]),
    ),
)
disaster = DisasterCharterExtension.ext(collection, add_if_missing=True)
disaster.activation_status = "open"
assert collection.extra_fields["disaster:activation_status"] == "open"

summaries = DisasterCharterExtension.summaries(collection)
summaries.activation_status = ["open", "closed"]
summaries.activation_id = pystac.RangeSummary(100, 200)
assert collection.summaries.to_dict()["disaster:activation_id"] == {
    "minimum": 100,
    "maximum": 200,
}
summaries.activation_status = None
assert "disaster:activation_status" not in collection.summaries.to_dict()
```

Summary setters accept lists, `pystac.RangeSummary` values, JSON Schema
dictionaries, or `None` to remove a summary. Setting a summary replaces its
previous representation. Summaries are managed separately from Collection-level
fields and are not computed automatically from Items.

The current generated summary accessor for resolution is
`summaries.disaster_resolution_class`, stored under
`disaster:disaster:resolution_class`. Item and Collection metadata instead use
`disaster.resolution_class`, stored under `disaster:resolution_class`.

## Validate a STAC object

After populating all metadata required by your schema, use PySTAC validation:

```python
item.validate()
```

Validation requires PySTAC's validation dependencies, which can be installed
with `python -m pip install 'pystac[validation]'`. It may retrieve schemas over
the network. Invalid documents raise `pystac.STACValidationError`. The examples
above demonstrate accessor behavior and do not claim full schema conformance.
