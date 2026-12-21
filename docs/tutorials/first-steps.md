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

# First steps

This tutorial creates an Item and adds Disaster Charter metadata using the Python
API. Install the package as described in the [installation guide](../how-to/install.md).

## Create and annotate an Item

```python
from datetime import UTC, datetime

import pystac
from pystac.extensions.disaster import DisasterCharterExtension

item = pystac.Item(
    id="flood-001",
    geometry=None,
    bbox=None,
    datetime=datetime(2026, 1, 1, tzinfo=UTC),
    properties={},
)
disaster = DisasterCharterExtension.ext(item, add_if_missing=True)
disaster.apply(
    activation_id=123,
    activation_status="open",
    class_="activation",
    types=["flood"],
    call_ids=[456],
)
assert DisasterCharterExtension.has_extension(item)
assert item.properties["disaster:class"] == "activation"
```

`add_if_missing=True` registers the schema on the Item. The wrapper changes the
Item's properties in place. `class_` is the Python name for the `disaster:class`
field.

## Serialize and read the metadata

Continue in the same Python session:

```python
document = item.to_dict()
restored_item = pystac.Item.from_dict(document)
restored = DisasterCharterExtension.ext(restored_item)
assert restored.activation_id == 123
assert restored.types == ["flood"]
```

Serialization preserves both the extension registration and the disaster
properties. This example checks metadata round-tripping; it does not run JSON
Schema validation.

Next, learn to [update fields, manage summaries, and validate objects](../how-to/use-extension.md).
