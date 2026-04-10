---
name: doubao-imagegen
description: "Generate raster images from requirements with Doubao or Seedream models on Volcengine. Use this for posters, covers, illustrations, ecommerce visuals, social graphics, and other bitmap assets generated from a text brief. Prefer this skill for text-to-image work; do not use it for SVG, HTML/CSS, or vector-first assets."
---

# Doubao ImageGen

## Overview

This skill turns a loose visual brief into a production-ready prompt and generates a local image file with a Doubao image model.

Use the bundled `scripts/generate_doubao_image.py` instead of writing one-off HTTP code.

## Reference loading

This skill supports on-demand reference loading through split files under `references/`.

Start with `references/index.md`, then read only the relevant files:

- managed prompt template resource: `references/template-library.json`
- posters, covers, banners: `references/templates-poster-cover.md`
- comic mind maps and explainer infographics: `references/templates-comic-infographic-mindmap.md`
- product and ecommerce visuals: `references/templates-product-ecommerce.md`
- illustration and character work: `references/templates-illustration-character.md`
- reference-image and image-to-image tasks: `references/templates-editing-reference.md`
- general official prompting rules: `references/official-principles.md`
- community prompt tooling ideas: `references/community-prompt-tools.md`

Do not load all reference files by default. Read only the files that match the current request.

## When to use

- The user wants an image generated from text requirements.
- The user explicitly mentions Doubao, Seedream, or Volcengine image generation.
- The output should be a bitmap asset such as a poster, hero image, illustration, concept image, cover, ecommerce creative, or social media visual.
- This also covers comic mind maps, infographic posters, and dense explainer graphics when the user wants them as raster images rather than editable diagrams.

## When not to use

- The user wants SVG, HTML/CSS, canvas, or another code-native asset.
- The user wants precise editing of an existing repo-native vector/logo system.
- The user needs a local browser UI flow more than an image-generation workflow.

## Workflow

1. Identify the asset goal.
   Decide what the image is for: poster, banner, cover, product visual, illustration, UI mockup, etc.

2. Pull out blockers only.
   Ask at most for the missing details that materially change the result, such as aspect ratio, exact on-image text, or style direction. If the brief is already specific enough, proceed.

3. Normalize the prompt.
   Rewrite the user's request into a compact structured prompt with these fields when useful:

   ```text
   Purpose:
   Subject:
   Scene/background:
   Style/medium:
   Composition/camera:
   Lighting/mood:
   Color palette:
   Text (verbatim):
   Constraints:
   Avoid:
   ```

   Rules:
   - Preserve exact user text for any copy that must appear in the image.
   - Put hard constraints near the end.
   - If the user gives a vague brief, add only tasteful details that improve image quality without changing intent.
   - If the user already wrote a detailed prompt, normalize it instead of expanding it heavily.

4. Choose model and path.
   - Default model: `doubao-seedream-5-0-lite-260128`
   - If the account does not have access to that model, switch to another supported model from `references/volcengine-api.md`.
   - In Ark custom online inference, pass the endpoint ID such as `ep-20260404125645-vcvr4` as the `--model` value.
   - If a Doubao chat or multimodal endpoint is available, use it as `--optimizer-model` to improve the prompt before image generation.
   - For project-bound assets, save under the current workspace such as `output/doubao-image/`.
   - Do not overwrite existing assets unless the user explicitly asks for replacement. The script already avoids clobbering by default.

5. Ensure credentials are available.
   The script checks these environment variables in order:
   - `DOUBAO_IMAGE_API_KEY`
   - `ARK_API_KEY`
   - `LAS_API_KEY`

   Endpoint configuration:
   - `DOUBAO_IMAGE_ENDPOINT` for a full endpoint URL
   - or `DOUBAO_IMAGE_BASE_URL` for a base URL that the script will extend with `/images/generations`

   Defaults:
   - Base URL defaults to Ark: `https://ark.cn-beijing.volces.com/api/v3`
   - If using LAS instead, set `DOUBAO_IMAGE_BASE_URL=https://operator.las.cn-beijing.volces.com/api/v1`

6. Run the script.

   Basic example:

   ```powershell
   python C:\Users\Administrator\.codex\skills\doubao-imagegen\scripts\generate_doubao_image.py `
     --prompt "Purpose: poster. Subject: futuristic tea brand launch poster. Style: premium Chinese sci-fi. Text (verbatim): 'New Tea Launch'." `
     --out-dir output\doubao-image
   ```

   With reference image:

   ```powershell
   python C:\Users\Administrator\.codex\skills\doubao-imagegen\scripts\generate_doubao_image.py `
     --prompt "Turn the reference image into a more premium ecommerce poster. Keep the main subject and improve lighting and material detail." `
     --image .\input\product.png `
     --out-dir output\doubao-image
   ```

   With explicit model and size:

   ```powershell
   python C:\Users\Administrator\.codex\skills\doubao-imagegen\scripts\generate_doubao_image.py `
     --prompt-file prompt.txt `
     --model doubao-seedream-4-5-251128 `
     --size 2048x3072 `
     --out output\doubao-image\launch-poster
   ```

   With prompt optimizer + image generator:

   ```powershell
   python C:\Users\Administrator\.codex\skills\doubao-imagegen\scripts\generate_doubao_image.py `
     --prompt "Create an AI image-generation skill cover in a premium blue-green futuristic style, with no text." `
     --optimizer-model ep-20260404125748-zlm2q `
     --model ep-20260404125645-vcvr4 `
     --out output\doubao-image\ai-skill-cover
   ```

   Dry run for debugging:

   ```powershell
   python C:\Users\Administrator\.codex\skills\doubao-imagegen\scripts\generate_doubao_image.py `
     --prompt "A minimalist book cover for AI agents" `
     --dry-run
   ```

7. Inspect and iterate.
   After generation:
   - Check subject accuracy, composition, text correctness, and style fit.
   - If iteration is needed, change one thing at a time.
   - Reuse the prior prompt and tighten only the weak part.

8. Report back clearly.
   Always return:
   - the final saved file path
   - the final model used
   - the final normalized prompt
   - any notable limitation, such as text rendering still needing refinement

## Script notes

The script is text-to-image first on purpose. Keep the workflow reliable and simple.

Supported useful flags:
- `--model`
- `--size`
- `--response-format`
- `--seed`
- `--guidance-scale`
- `--watermark auto|on|off`
- Watermark is disabled by default. Pass `--watermark on` only when you explicitly want it.
- `--image` for image-to-image / reference-image generation
- `--image-encoding raw|data-uri`
- Local reference images default to `data-uri` because Ark image generation expects a URL-like image field; pass `--image-encoding raw` only for endpoints that explicitly require plain base64.
- `--auto-rewrite` and `--no-auto-rewrite`
- `--optimizer-model` to enable LLM prompt optimization before image generation
- `--optimizer-template-category` to force a managed template category
- `--template-library` to point at the prompt template resource file
- `--sequential-image-generation` and `--max-images`
- `--out` or `--out-dir`
- `--overwrite`
- `--write-metadata`
- `--dry-run`

Read `references/volcengine-api.md` when you need the current endpoint or model notes.

## Displaying the result in Codex desktop

When the user wants to see the image in the current chat, render the saved local file inline with Markdown:

```md
![generated image](C:/absolute/path/to/generated-image.png)
```
