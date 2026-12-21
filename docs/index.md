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

# pystac-ext-disaster

Use `pystac-ext-disaster` to read and update Disaster Charter metadata on PySTAC
Items and Collections, including Collection summaries. The module wraps the
Disaster extension schema version **1.1.0**.

## Quick start

Install with Python 3.11 or newer:

```bash
python -m pip install pystac-ext-disaster
```

```python
from datetime import UTC, datetime

import pystac
from pystac.extensions.disaster import DisasterCharterExtension

item = pystac.Item("flood-001", None, None, datetime(2026, 1, 1, tzinfo=UTC), {})
disaster = DisasterCharterExtension.ext(item, add_if_missing=True)
disaster.apply(activation_id=123, class_="activation", types=["flood"])
assert item.properties["disaster:activation_id"] == 123
```

The wrapper updates the original STAC object in place. Property assignment does
not perform full JSON Schema validation.

## Explore the documentation

- [First steps](tutorials/first-steps.md): create an Item and round-trip its metadata.
- [How-to guides](how-to/index.md): install the package and manage extension fields.
- [API reference](reference/api.md): inspect fields, methods, and supported targets.
- [Architecture](explanation/architecture.md): understand storage and validation.
