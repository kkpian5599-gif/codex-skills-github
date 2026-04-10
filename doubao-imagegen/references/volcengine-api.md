# Volcengine / Doubao image API notes

Read this file only when choosing endpoints, models, or request parameters.

## Official docs consulted

- Ark online inference base URL and `ARK_API_KEY` example:
  `https://www.volcengine.com/docs/82379/2121998`
- Ark image generation API entry:
  `https://www.volcengine.com/docs/82379/1666945`
- LAS image generation reference with supported models and request fields:
  `https://www.volcengine.com/docs/6492/2172373`
- 2026 LAS release notes mentioning Seedream 5.0 support and new request fields:
  `https://www.volcengine.com/docs/6492/2165228`
- Seedream 3.0 prompt guide:
  `https://www.volcengine.com/docs/82379/1795150`

## Endpoint patterns

Ark:

- Base URL: `https://ark.cn-beijing.volces.com/api/v3`
- Image endpoint: `https://ark.cn-beijing.volces.com/api/v3/images/generations`
- Typical credential env var: `ARK_API_KEY`
- For custom online inference in Ark, use the endpoint ID such as `ep-...` as the `model` field.

LAS:

- Full image endpoint: `https://operator.las.cn-beijing.volces.com/api/v1/images/generations`
- Compatible base URL for this skill: `https://operator.las.cn-beijing.volces.com/api/v1`
- Typical credential env var: `LAS_API_KEY`

This skill accepts either a full endpoint or a base URL and normalizes to `/images/generations`.

## Model snapshot

From the official LAS image-generation docs and 2026 release notes available on 2026-04-04, the documented Seedream image models include:

- `doubao-seedream-5-0-lite-260128`
- `doubao-seedream-5-0-260128`
- `doubao-seedream-4-5-251128`
- `doubao-seedream-4-0-250828`
- `doubao-seedream-3-0-t2i-250415`

Notes:

- `doubao-seedream-3.0-t2i` is text-to-image only.
- Seedream 5.0 series adds newer request capabilities such as `tools` and `output_format` per the 2026 release notes.
- Older 3.0 / 4.0 / 4.5 families may default to JPEG output and may not honor all newer optional parameters.

## Common request fields

The official docs list these common image-generation fields:

- `model`
- `prompt`
- `image`
- `size`
- `response_format`
- `watermark`
- `guidance_scale`
- `seed`

Current public examples around the official Ark docs also show:

- `sequential_image_generation`
- `sequential_image_generation_options.max_images`

Practical interpretation:

- `image` can be a single reference image for image-to-image.
- `image` can also be a list for multi-reference generation on supported models.
- `sequential_image_generation=auto` is used for grouped multi-image generation on supported models.

Common `response_format` values:

- `url`
- `b64_json`

This skill defaults to `b64_json` so the result can be saved locally without an extra hosting step.

## Practical guidance

- Prefer Chinese prompts when the user brief is Chinese, especially for poster copy, cultural style cues, and local design context.
- Use exact quoted text for any words that must appear in the image.
- When rendering text matters, keep the text short and explicit, then iterate if needed.
- If a model rejects a parameter, retry without that optional field instead of rewriting the whole workflow.
