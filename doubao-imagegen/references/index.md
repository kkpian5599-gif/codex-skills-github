# Prompt Reference Index

Use this file as the router for on-demand reference loading.

Do not read every reference file by default. Read only:

- `template-library.json` first when you want the managed prompt template resource in machine-readable form.
- `official-principles.md` first when you need high-level prompt rules.
- `templates-poster-cover.md` for posters, covers, banners, and social visuals.
- `templates-comic-infographic-mindmap.md` for comic mind maps, dense explainers, tutorial posters, and sticker-heavy information graphics.
- `templates-product-ecommerce.md` for product shots, ecommerce main images, and detail-page visuals.
- `templates-illustration-character.md` for concept art, characters, story scenes, mascots, and stylized illustrations.
- `templates-editing-reference.md` for image-to-image, reference-image generation, style transfer, background change, and controlled edits.
- `community-prompt-tools.md` only when you want community tooling ideas, wildcard prompt expansion, or prompt-rewriting workflows.

Selection rules:

- If the user asks for a poster, cover, KV, splash, or branded visual, read `templates-poster-cover.md`.
- If the user asks for a mind map, infographic, explainer board, comic process poster, or dense tutorial visual, read `templates-comic-infographic-mindmap.md`.
- If the user asks for a product hero, ecommerce main image, packaging visual, or clean catalog shot, read `templates-product-ecommerce.md`.
- If the user asks for an illustration, mascot, anime, game art, or world-building scene, read `templates-illustration-character.md`.
- If the user provides one or more reference images or asks to preserve subject/style/layout, read `templates-editing-reference.md`.
- If the brief is generic and you want stronger prompt expansion patterns, read `official-principles.md`, then inspect `template-library.json`, and only then optionally `community-prompt-tools.md`.

Source notes:

- Official guidance is distilled primarily from Volcengine Seedream prompt guides.
- `template-library.json` is the maintained source of reusable templates.
- Community notes are secondary references and are not Doubao-specific by default.
