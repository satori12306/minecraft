# Dataset Format

## Scope

This document defines placeholder dataset contracts only. It does not prescribe final training data pipelines.

## Suggested Layout

```text
data/
├─ raw/
├─ processed/
└─ samples/
```

## Example Request Payload

Inputs should be serializable into the shared request schema:

- `request_id`: unique identifier
- `text_command`: optional natural language instruction
- `image_path`: optional image or frame reference
- `metadata`: optional free-form metadata

## Future Dataset Integration

Later implementations should add concrete loaders inside `vision/dataset.py` and `language/dataset.py` while preserving the shared schema layer in `common/schemas/`.

