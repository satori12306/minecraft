# Design Notes

## Objective

This project is intentionally split into replaceable modules so that vision, language, and fusion implementations can evolve independently.

## Boundary Rules

- `common` owns shared schemas and protocols.
- `vision` only processes visual inputs and emits vision schemas.
- `language` only processes language inputs and emits language schemas.
- `fusion` combines typed outputs from vision and language into a fused plan schema.
- `demo` orchestrates module calls without embedding model logic.
- `tools` provides repository utilities and helper CLIs.

## Interface Strategy

Each module exposes abstract interfaces and placeholder service objects. Future implementations should subclass or satisfy those interfaces without changing external schemas.

## Non-Goals In This Phase

- model implementation
- training loops
- inference logic
- domain-specific decision rules

