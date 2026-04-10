# Community Prompt Tools and Patterns

Read this only when you want extra ideas beyond the official Seedream guides.

These are secondary references checked online on 2026-04-04.

This file intentionally excludes older keyword-heavy prompt galleries that push model-agnostic token stuffing. For Doubao Seedream, those patterns are usually less reliable than clean natural-language prompting.

## PromptEnhancer

Source:

- `https://github.com/Hunyuan-PromptEnhancer/PromptEnhancer`

Why it matters:

- It is a dedicated prompt-rewriting project for text-to-image and image-to-image tasks.
- Its public description emphasizes intent preservation, structured rewriting, and separate flows for text-only versus image-edit tasks.

Use as inspiration for skill behavior:

- Keep user intent stable.
- Split prompt rewriting into text-to-image and image-edit branches.
- Preserve subject, action, style, layout, and attributes explicitly.

## dynamicprompts

Source:

- `https://github.com/adieyal/dynamicprompts`

Why it matters:

- It provides a wildcard and template system for prompt families.
- It is useful when one stable template should generate many style or composition variants.

Use as inspiration for skill behavior:

- Maintain reusable phrase lists for style, lighting, and composition.
- Generate controlled variants without rewriting the whole prompt from scratch.
- Keep reusable template resources separate from the main skill instructions.

## Practical policy for this skill

- Prefer official Seedream guidance first.
- Use community references to improve template structure and controlled variant generation.
- Do not treat Stable Diffusion-specific syntax as automatically valid for Doubao.
- Convert community ideas into clean natural-language Seedream prompts before use.
