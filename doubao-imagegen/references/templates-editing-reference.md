# Templates: Editing and Reference Images

Use when the user supplies one or more images or wants the output to preserve subject identity, composition, style, product geometry, or layout cues.

## Control rule

For reference-image tasks, always state explicitly:

- what must stay the same
- what may change
- whether the reference image controls subject identity, composition, style, palette, or all of the above

## Template A: Preserve subject, change style

```text
Purpose: image-to-image style transformation
Primary request: change the reference image into <new style>
Reference image constraints: preserve the main subject identity, silhouette, key shapes, and overall composition cues from the reference image
Subject: same subject as reference
Scene/background: adapt only as needed for the new style
Style/medium: <new target style>
Composition/camera: stay close to the reference framing
Lighting/mood: update only if required by the target style
Color palette: aligned to the target style
Text (verbatim): none unless explicitly requested
Constraints: keep subject recognizable, no watermark
Avoid: replacing the subject, changing core pose without permission, extra elements
```

## Template B: Preserve product, upgrade commercial quality

```text
Purpose: product image enhancement
Primary request: turn the reference product image into a more premium commercial visual
Reference image constraints: preserve product shape, proportions, logo placement, packaging details, and color identity
Subject: the original product only
Scene/background: cleaner and more premium than the reference
Style/medium: polished product advertising visual
Composition/camera: product-forward framing, stable geometry
Lighting/mood: stronger highlight control and material clarity
Color palette: faithful to the product brand
Text (verbatim): none
Constraints: no geometry drift, no label corruption, no watermark
Avoid: changing packaging design, adding unrelated props, over-stylization
```

## Template C: Background replacement only

```text
Purpose: background replacement
Primary request: replace only the background with <new background>
Reference image constraints: keep the subject, pose, edges, and outfit exactly as in the reference
Subject: identical to the reference
Scene/background: <new environment>
Style/medium: match the realism or style level of the original subject
Composition/camera: keep original framing
Lighting/mood: harmonize the new background with the subject lighting
Text (verbatim): none
Constraints: change only the background, no watermark
Avoid: altering the face, body, hands, product geometry, or crop
```

## Template D: Multi-reference fusion

```text
Purpose: multi-reference generation
Primary request: combine subject/style/layout cues from multiple references into one coherent image
Reference image constraints:
- Reference 1 controls: <subject or identity>
- Reference 2 controls: <style or palette>
- Reference 3 controls: <composition or environment>
Subject: clearly specify the final hero subject
Scene/background: specify the final environment
Style/medium: specify the final output style
Composition/camera: specify which reference dominates framing
Lighting/mood: make it coherent across merged inputs
Text (verbatim): none unless requested
Constraints: coherent fusion, preserve the required source cues, no watermark
Avoid: conflicting visual logic, multiple focal subjects, random artifacts
```

