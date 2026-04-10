# Official Prompting Principles

This file distills the official Volcengine Seedream prompt guidance into reusable rules.

Checked online on 2026-04-04 from:

- Seedream 3.0 prompt guide: `https://www.volcengine.com/docs/82379/1795150`
- Seedream 4.0-5.0 prompt guide: `https://www.volcengine.com/docs/82379/1829186`

## Core rules

1. Prefer clear natural language over keyword spam.
   Describe the scene as a coherent picture: subject + action + environment.

2. Keep aesthetic modifiers compact.
   Use short phrases for style, color, lighting, composition, lens, and mood.

3. Long prompts are not automatically better.
   If the user already has a strong brief, keep it focused instead of bloating it.

4. State the image purpose when useful.
   Examples:
   - PPT cover background
   - ad poster
   - documentary photography
   - ecommerce product visual

5. Use professional source-language terms when precision matters.
   English camera or art terms often resolve more reliably than awkward translated jargon.

6. Distinguish content from aesthetics.
   - Content: who/what/where/doing what
   - Aesthetics: style, palette, light, framing, atmosphere

7. Put constraints explicitly.
   Examples:
   - no text
   - no watermark
   - keep one subject only
   - preserve face and outfit

8. For text in images, keep copy short and exact.
   Use verbatim text and avoid long paragraphs.

## Reusable prompt shape

Use this structure when the user brief is loose:

```text
Purpose:
Primary request:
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

## Strong modifier buckets

Use sparingly and only when they fit the brief.

Color:
- blue-green palette
- cool-toned
- warm sunset palette
- low saturation
- high contrast
- clean transparent tones

Lighting:
- cinematic lighting
- soft studio lighting
- rim light
- dappled light
- golden hour light
- neon glow
- low-key lighting

Composition:
- centered composition
- strong focal point
- close-up
- wide shot
- top-down shot
- negative space for title
- diagonal composition
- vanishing-point composition

Texture/style:
- film grain
- liquid metal
- flat illustration
- 3D cartoon
- retro snapshot
- Riso print style
- Chinese style illustration
- atmospheric vibe

## Decision rule

- If the user wants reliability, simplify and clarify.
- If the user wants exploration, keep one stable core subject and vary only style/composition/light.

