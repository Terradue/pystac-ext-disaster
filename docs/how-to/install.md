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

# Install

## Requirements

The package requires Python 3.11 or newer and PySTAC `>=1,<2`. Installing the
package also installs its PySTAC dependency. It provides a Python API; there is
no command-line entry point.

## From PyPI

```bash
python -m pip install pystac-ext-disaster
```

## From source

```bash
git clone https://github.com/Terradue/pystac-ext-disaster.git
cd pystac-ext-disaster
python -m pip install .
```

Check the installed module:

```bash
python -c "from pystac.extensions.disaster import DisasterCharterExtension; print(DisasterCharterExtension.get_schema_uri())"
```

The schema URI should end in `/v1.1.0/schema.json`.

## Build the documentation locally

From the repository root, install the documentation tools used by the docs
workflow and build the site:

```bash
python -m pip install 'mkdocs==1.6.1' 'mkdocs-material==9.8.1' 'mkdocstrings[python]==1.0.8'
mkdocs build --strict
mkdocs serve
```

The API reference reads the module under `src/`. Generated HTML is written to
`site/`.
