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

# Architecture

## A generated PySTAC extension

The public API lives in `src/pystac/extensions/disaster.py` and is imported as
`pystac.extensions.disaster`. It contains two wrappers:

- `DisasterCharterExtension` manages Item and Collection fields.
- `SummariesDisasterCharterExtension` manages Collection summaries.

The generated module identifies schema version 1.1.0 through `SCHEMA_URI`.
Its field maps describe the Python names, serialized keys, and supported targets.
Generated Python must be updated through the source schema and generation
workflow. This repository's current Taskfile does not expose a model-generation
task.

## Storage and mutation

Wrappers retain the original PySTAC object. Item fields are written into
`item.properties`; Collection fields are written into `collection.extra_fields`.
Summary fields use `collection.summaries`. Updates are visible immediately and
are included when PySTAC serializes the object.

Omitted fields in `apply()` remain unchanged. Assigning `None` removes a field,
while `set_null()` stores explicit JSON null. These represent distinct serialized
states even though a property getter returns `None` for both.

## Registration and validation

Registration adds the exact versioned schema URI to `stac_extensions`. Repeated
registration does not add duplicate entries. The extension supports Items,
Collections, and Collection summaries; it does not support Catalog metadata or
Asset metadata.

Type annotations guide callers, and accessor checks reject unsupported field
targets. Setters do not enforce the complete JSON Schema contract at runtime.
Use PySTAC validation to check constraints after constructing a complete STAC
object. Registration alone does not establish validity, and no schema-version
migration is performed.

The tests in `tests/test_disaster.py` exercise registration and field lifecycle
behavior on Items and Collections. They do not establish full schema conformance.
