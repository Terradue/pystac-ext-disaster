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

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

### Changed

### Deprecated

### Removed

### Fixed

### Security

## [1.1.0] - 2026-12-21

### Changed

- Register the [Disaster v1.1.0 schema](https://terradue.github.io/stac-extensions-disaster/v1.1.0/schema.json) on Items and Collections. Existing v1.0.0 registrations require explicit migration.
- Support `storm_hurricane` and `explosive_event` in the typed `disaster:types` accessor. The schema still accepts the deprecated `storm_hurricane_rural`, `storm_hurricane_urban`, `flood_large` and `flood_flash` values.

## [1.0.0] - 2026-12-21

### Added

- Initial project release.

[Unreleased]: https://github.com/Terradue/pystac-ext-disaster/compare/v1.1.0...HEAD
[1.1.0]: https://github.com/Terradue/pystac-ext-disaster/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/Terradue/pystac-ext-disaster/releases/tag/v1.0.0
