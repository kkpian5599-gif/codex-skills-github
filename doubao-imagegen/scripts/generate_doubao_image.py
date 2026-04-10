#!/usr/bin/env python3
"""
Generate a local image with a Doubao / Seedream image model.

This script supports:
- text-to-image
- image-to-image / reference-image generation via the `image` field
- deterministic prompt normalization for loose Chinese or English briefs
- optional prompt optimization through a Doubao chat / multimodal model
- managed prompt-template resources
"""

from __future__ import annotations

import argparse
import base64
import binascii
import json
import mimetypes
import os
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

DEFAULT_BASE_URL = "https://ark.cn-beijing.volces.com/api/v3"
DEFAULT_MODEL = "doubao-seedream-5-0-lite-260128"
DEFAULT_OUTPUT_DIR = Path("output") / "doubao-image"
DEFAULT_TEMPLATE_LIBRARY = (
    Path(__file__).resolve().parent.parent / "references" / "template-library.json"
)
API_KEY_ENV_CANDIDATES = (
    "DOUBAO_IMAGE_API_KEY",
    "ARK_API_KEY",
    "LAS_API_KEY",
)
OPTIMIZER_API_KEY_ENV_CANDIDATES = (
    "DOUBAO_PROMPT_OPTIMIZER_API_KEY",
    "DOUBAO_IMAGE_API_KEY",
    "ARK_API_KEY",
    "LAS_API_KEY",
)
PROMPT_STRUCTURE_MARKERS = (
    "Purpose:",
    "Subject:",
    "Scene/background:",
    "Style/medium:",
    "Composition/camera:",
    "Lighting/mood:",
    "Color palette:",
    "Text (verbatim):",
    "Constraints:",
    "Avoid:",
    "用途:",
    "主体:",
    "场景:",
    "风格:",
    "构图:",
    "光线与氛围:",
    "色彩:",
    "文字:",
    "约束:",
    "避免:",
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate an image with a Doubao / Seedream model and save it locally."
    )
    prompt_group = parser.add_mutually_exclusive_group()
    prompt_group.add_argument("--prompt", help="Prompt text to send to the model.")
    prompt_group.add_argument(
        "--prompt-file",
        help="Read prompt text from a UTF-8 text file.",
    )

    parser.add_argument("--api-key", help="API key. Falls back to environment variables.")
    parser.add_argument(
        "--endpoint",
        help="Full endpoint URL or base URL. If it does not end with /images/generations, the suffix is appended.",
    )
    parser.add_argument(
        "--base-url",
        help="Base URL alias for --endpoint.",
    )
    parser.add_argument(
        "--model",
        default=os.getenv("DOUBAO_IMAGE_MODEL", DEFAULT_MODEL),
        help=f"Model name. Default: {DEFAULT_MODEL}",
    )
    parser.add_argument("--size", help="Image size string such as 2K or 2048x3072.")
    parser.add_argument(
        "--response-format",
        choices=("b64_json", "url"),
        default="b64_json",
        help="Response format requested from the API.",
    )
    parser.add_argument("--seed", type=int, help="Optional seed.")
    parser.add_argument("--guidance-scale", type=float, help="Optional guidance scale.")
    parser.add_argument(
        "--watermark",
        choices=("auto", "on", "off"),
        default="off",
        help="Whether to ask the model API to keep watermarking behavior automatic, enabled, or disabled. Default: off.",
    )
    parser.add_argument(
        "--image",
        action="append",
        default=[],
        help="Reference image URL or local image path. Repeat to pass multiple reference images when the model supports it.",
    )
    parser.add_argument(
        "--image-encoding",
        choices=("raw", "data-uri"),
        default="data-uri",
        help="How local reference images are encoded before sending. Default: data URI.",
    )
    parser.add_argument(
        "--sequential-image-generation",
        choices=("auto", "disabled"),
        help="Optional grouping mode for models that support sequential image generation.",
    )
    parser.add_argument(
        "--max-images",
        type=int,
        help="Max images for sequential image generation when supported.",
    )
    parser.add_argument(
        "--auto-rewrite",
        dest="auto_rewrite",
        action="store_true",
        help="Automatically normalize loose requirements into a stronger structured prompt. Enabled by default.",
    )
    parser.add_argument(
        "--no-auto-rewrite",
        dest="auto_rewrite",
        action="store_false",
        help="Send the prompt as-is without deterministic rewrite.",
    )
    parser.set_defaults(auto_rewrite=True)
    parser.add_argument(
        "--optimizer-model",
        default=os.getenv("DOUBAO_PROMPT_OPTIMIZER_MODEL"),
        help="Optional chat or multimodal model or endpoint ID used to optimize prompts before image generation.",
    )
    parser.add_argument(
        "--optimizer-api-key",
        help="Prompt optimizer API key. Falls back to optimizer-specific or shared environment variables.",
    )
    parser.add_argument(
        "--optimizer-endpoint",
        help="Full prompt optimizer endpoint URL or base URL. If it does not end with /chat/completions, the suffix is appended.",
    )
    parser.add_argument(
        "--optimizer-base-url",
        default=os.getenv("DOUBAO_PROMPT_OPTIMIZER_BASE_URL"),
        help="Prompt optimizer base URL alias for --optimizer-endpoint.",
    )
    parser.add_argument(
        "--optimizer-template-category",
        help="Optional explicit prompt-template category loaded from the managed template library.",
    )
    parser.add_argument(
        "--optimizer-temperature",
        type=float,
        default=0.2,
        help="Prompt optimizer temperature. Default: 0.2",
    )
    parser.add_argument(
        "--optimizer-timeout",
        type=int,
        default=120,
        help="Prompt optimizer timeout in seconds. Default: 120",
    )
    parser.add_argument(
        "--no-llm-optimizer",
        action="store_true",
        help="Disable the LLM prompt optimizer even if an optimizer model is configured.",
    )
    parser.add_argument(
        "--optimizer-use-images",
        dest="optimizer_use_images",
        action="store_true",
        help="Allow reference images to be sent to the prompt optimizer when available. Enabled by default.",
    )
    parser.add_argument(
        "--no-optimizer-use-images",
        dest="optimizer_use_images",
        action="store_false",
        help="Do not send reference images to the prompt optimizer.",
    )
    parser.set_defaults(optimizer_use_images=True)
    parser.add_argument(
        "--template-library",
        default=str(DEFAULT_TEMPLATE_LIBRARY),
        help="Path to the managed prompt template resource JSON.",
    )
    parser.add_argument(
        "--list-template-categories",
        action="store_true",
        help="Print available template categories from the managed template library and exit.",
    )
    parser.add_argument(
        "--out",
        help="Output file path. Extension may be omitted.",
    )
    parser.add_argument(
        "--out-dir",
        help=f"Output directory when --out is not given. Default: {DEFAULT_OUTPUT_DIR}",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite the output file if it already exists.",
    )
    parser.add_argument(
        "--write-metadata",
        action="store_true",
        help="Write a sidecar metadata JSON file next to the image.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print the resolved request payload and output path without calling the API.",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=180,
        help="HTTP timeout in seconds. Default: 180",
    )
    return parser


def read_prompt(args: argparse.Namespace) -> str:
    if args.prompt:
        prompt = args.prompt.strip()
    elif args.prompt_file:
        prompt = Path(args.prompt_file).read_text(encoding="utf-8").strip()
    else:
        prompt = sys.stdin.read().strip()

    if not prompt:
        raise SystemExit("Provide --prompt, --prompt-file, or prompt text on stdin.")

    return prompt


def resolve_api_key(explicit: str | None) -> str:
    if explicit:
        return explicit

    for env_name in API_KEY_ENV_CANDIDATES:
        env_value = os.getenv(env_name)
        if env_value:
            return env_value

    raise SystemExit(
        "No API key found. Set DOUBAO_IMAGE_API_KEY, ARK_API_KEY, or LAS_API_KEY, or pass --api-key."
    )


def normalize_endpoint(raw_endpoint: str | None, raw_base_url: str | None) -> str:
    candidate = (
        raw_endpoint
        or raw_base_url
        or os.getenv("DOUBAO_IMAGE_ENDPOINT")
        or os.getenv("DOUBAO_IMAGE_BASE_URL")
        or DEFAULT_BASE_URL
    )
    candidate = candidate.rstrip("/")
    if candidate.endswith("/images/generations"):
        return candidate
    return f"{candidate}/images/generations"


def slugify_prompt(prompt: str, limit: int = 48) -> str:
    normalized = re.sub(r"\s+", " ", prompt).strip().lower()
    normalized = re.sub(r"[^a-z0-9]+", "-", normalized)
    normalized = normalized.strip("-")
    if not normalized:
        normalized = "image"
    return normalized[:limit].rstrip("-") or "image"


def build_output_stub(args: argparse.Namespace, prompt: str) -> Path:
    if args.out:
        return Path(args.out).expanduser()

    out_dir = Path(args.out_dir).expanduser() if args.out_dir else DEFAULT_OUTPUT_DIR
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    slug = slugify_prompt(prompt)
    return out_dir / f"{timestamp}-{slug}"


def detect_extension(data: bytes, url: str | None = None) -> str:
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return ".png"
    if data.startswith(b"\xff\xd8\xff"):
        return ".jpg"
    if data.startswith(b"GIF87a") or data.startswith(b"GIF89a"):
        return ".gif"
    if data.startswith(b"BM"):
        return ".bmp"
    if data.startswith(b"RIFF") and data[8:12] == b"WEBP":
        return ".webp"
    if data.startswith((b"II*\x00", b"MM\x00*")):
        return ".tiff"

    if url:
        suffix = Path(urlparse(url).path).suffix.lower()
        if suffix in {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp", ".tiff"}:
            return ".jpg" if suffix == ".jpeg" else suffix

    return ".png"


def uniquify_path(path: Path) -> Path:
    if not path.exists():
        return path

    stem = path.stem
    suffix = path.suffix
    parent = path.parent
    counter = 2
    while True:
        candidate = parent / f"{stem}-{counter}{suffix}"
        if not candidate.exists():
            return candidate
        counter += 1


def finalize_output_path(stub: Path, extension: str, overwrite: bool) -> Path:
    path = stub.expanduser()
    if not path.suffix:
        path = path.with_suffix(extension)
    if overwrite:
        return path.resolve()
    return uniquify_path(path.resolve())


def contains_cjk(text: str) -> bool:
    return bool(re.search(r"[\u3400-\u9fff]", text))


def looks_structured(text: str) -> bool:
    return sum(1 for marker in PROMPT_STRUCTURE_MARKERS if marker in text) >= 2


def normalize_whitespace(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def extract_quoted_text(text: str) -> str | None:
    matches = re.findall(r"[\"“”'‘’]([^\"“”'‘’]{1,80})[\"“”'‘’]", text)
    if not matches:
        return None
    unique = []
    for item in matches:
        stripped = item.strip()
        if stripped and stripped not in unique:
            unique.append(stripped)
    if not unique:
        return None
    return " / ".join(unique)


def infer_purpose_zh(text: str) -> str:
    mapping = {
        "海报": "海报设计",
        "封面": "封面图",
        "banner": "横幅视觉",
        "头图": "头图",
        "主图": "电商主图",
        "详情页": "电商详情页视觉",
        "插画": "插画",
        "壁纸": "壁纸",
        "logo": "品牌视觉探索图",
        "图标": "图标概念图",
    }
    lower = text.lower()
    for keyword, purpose in mapping.items():
        if keyword in lower:
            return purpose
    return "高质量视觉创意图"


def infer_purpose_en(text: str) -> str:
    lower = text.lower()
    mapping = {
        "poster": "poster design",
        "cover": "cover image",
        "banner": "banner visual",
        "hero": "hero image",
        "product": "product visual",
        "illustration": "illustration",
        "wallpaper": "wallpaper",
        "logo": "brand concept visual",
    }
    for keyword, purpose in mapping.items():
        if keyword in lower:
            return purpose
    return "high-quality visual asset"


def infer_style_zh(text: str) -> str:
    lower = text.lower()
    if "写实" in text or "摄影" in text:
        return "写实风格，细节自然，材质可信"
    if "3d" in lower or "三维" in text:
        return "高质量 3D 视觉，体积光和材质表现清晰"
    if "插画" in text or "二次元" in text:
        return "高完成度插画风格，线条与色块干净"
    if "国风" in text:
        return "现代国风审美，兼顾设计感与氛围感"
    return "高质量商业视觉风格，设计感强，细节丰富"


def infer_style_en(text: str) -> str:
    lower = text.lower()
    if "photo" in lower or "photoreal" in lower:
        return "photorealistic, clean details, believable materials"
    if "3d" in lower:
        return "high-end 3D render, strong materials, cinematic lighting"
    if "illustration" in lower or "anime" in lower:
        return "high-fidelity illustration with clean shapes and strong readability"
    return "high-quality commercial visual, polished, detailed, and aesthetically strong"


def infer_composition_zh(purpose: str) -> str:
    if "海报" in purpose or "封面" in purpose:
        return "主体突出，层级清晰，留出适合标题或文案的版面空间"
    if "电商" in purpose:
        return "主体居中清晰，卖点易读，适合商品展示"
    return "构图完整，视觉中心明确，前中后景层次清晰"


def infer_composition_en(purpose: str) -> str:
    if "poster" in purpose or "cover" in purpose:
        return "clear focal subject, strong hierarchy, usable negative space for title or copy"
    if "product" in purpose:
        return "clean product-forward composition with immediate readability"
    return "clear focal point, layered depth, balanced and production-ready composition"


def infer_lighting_zh(text: str) -> str:
    if "夜" in text or "霓虹" in text:
        return "电影感光影，层次鲜明，重点区域有清晰高光"
    if "温暖" in text or "日落" in text:
        return "暖色调光线，氛围柔和但主体仍清晰"
    return "光线自然且有设计感，主体清晰，氛围完整"


def infer_lighting_en(text: str) -> str:
    lower = text.lower()
    if "night" in lower or "neon" in lower:
        return "cinematic lighting with crisp highlights and clear depth"
    if "sunset" in lower or "warm" in lower:
        return "warm lighting with a polished but readable atmosphere"
    return "clean, intentional lighting with strong subject readability"


def infer_palette_zh(text: str) -> str:
    if "红" in text:
        return "围绕红色系展开，并保持高级感"
    if "蓝" in text:
        return "围绕蓝色系展开，并保持通透质感"
    if "黑金" in text:
        return "黑金配色，强调质感与对比"
    return "配色统一，干净通透，避免脏灰"


def infer_palette_en(text: str) -> str:
    lower = text.lower()
    if "red" in lower:
        return "red-led palette with controlled contrast and premium finish"
    if "blue" in lower:
        return "blue-led palette with clarity and depth"
    if "black and gold" in lower:
        return "black and gold palette with premium contrast"
    return "cohesive palette, clean contrast, no muddy tones"


def normalize_prompt(prompt: str, has_reference_images: bool, auto_rewrite: bool) -> tuple[str, bool]:
    text = prompt.strip()
    if not auto_rewrite or looks_structured(text):
        return text, False

    quoted_text = extract_quoted_text(text)

    if contains_cjk(text):
        purpose = infer_purpose_zh(text)
        lines = [
            f"用途: {purpose}",
            f"核心需求: {normalize_whitespace(text)}",
            "主体: 严格围绕用户需求中的主体、动作和场景展开，不偏题，不过度发挥。",
            f"风格: {infer_style_zh(text)}",
            f"构图: {infer_composition_zh(purpose)}",
            f"光线与氛围: {infer_lighting_zh(text)}",
            f"色彩: {infer_palette_zh(text)}",
        ]
        if has_reference_images:
            lines.append(
                "参考图约束: 参考输入图中的主体特征、构图、风格或色彩倾向；只在用户明确要求的范围内变化。"
            )
        if quoted_text:
            lines.append(f"文字(必须准确渲染): {quoted_text}")
        else:
            lines.append("文字: 除非用户明确要求，否则不要添加任何文字、logo 或水印。")
        lines.append("约束: 高清、高细节、主体完整、边缘自然、避免畸形、避免模糊、避免多余元素。")
        return "\n".join(lines), True

    purpose = infer_purpose_en(text)
    lines = [
        f"Purpose: {purpose}",
        f"Primary request: {normalize_whitespace(text)}",
        "Subject: stay tightly aligned with the user's requested subject, action, and scene; do not add unrelated elements.",
        f"Style/medium: {infer_style_en(text)}",
        f"Composition/camera: {infer_composition_en(purpose)}",
        f"Lighting/mood: {infer_lighting_en(text)}",
        f"Color palette: {infer_palette_en(text)}",
    ]
    if has_reference_images:
        lines.append(
            "Reference image constraints: preserve the relevant subject traits, composition, style, or palette cues from the input image(s); change only what the request requires."
        )
    if quoted_text:
        lines.append(f'Text (verbatim): "{quoted_text}"')
    else:
        lines.append("Text (verbatim): none unless the user explicitly asked for text, logos, or labels.")
    lines.append("Constraints: high detail, clean edges, coherent anatomy, no extra objects, no blur, no watermark.")
    return "\n".join(lines), True


def is_url(value: str) -> bool:
    parsed = urlparse(value)
    return parsed.scheme in {"http", "https", "data"}


def encode_local_image(path_str: str, encoding_mode: str) -> str:
    path = Path(path_str).expanduser().resolve()
    if not path.exists():
        raise SystemExit(f"Reference image not found: {path}")
    raw = path.read_bytes()
    encoded = base64.b64encode(raw).decode("ascii")
    if encoding_mode == "raw":
        return encoded
    mime_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return f"data:{mime_type};base64,{encoded}"


def resolve_reference_images(image_inputs: list[str], encoding_mode: str) -> list[str]:
    resolved = []
    for item in image_inputs:
        if is_url(item):
            resolved.append(item)
        else:
            resolved.append(encode_local_image(item, encoding_mode))
    return resolved


def resolve_api_key_from_candidates(
    explicit: str | None,
    candidates: tuple[str, ...],
    error_message: str,
) -> str:
    if explicit:
        return explicit

    for env_name in candidates:
        env_value = os.getenv(env_name)
        if env_value:
            return env_value

    raise SystemExit(error_message)


def normalize_endpoint_with_suffix(
    raw_endpoint: str | None,
    raw_base_url: str | None,
    env_endpoint: str | None,
    env_base_url: str | None,
    suffix: str,
) -> str:
    candidate = raw_endpoint or raw_base_url or env_endpoint or env_base_url or DEFAULT_BASE_URL
    candidate = candidate.rstrip("/")
    if candidate.endswith(suffix):
        return candidate
    return f"{candidate}{suffix}"


def load_template_library(path_str: str) -> dict[str, Any]:
    path = Path(path_str).expanduser().resolve()
    if not path.exists():
        raise SystemExit(f"Template library not found: {path}")
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict) or not isinstance(data.get("categories"), dict):
        raise SystemExit(f"Invalid template library format: {path}")
    return data


def list_template_categories(library: dict[str, Any]) -> dict[str, Any]:
    output: dict[str, Any] = {}
    categories = library.get("categories", {})
    if isinstance(categories, dict):
        for key, value in categories.items():
            if isinstance(value, dict):
                output[key] = {
                    "display_name": value.get("display_name"),
                    "when_to_use": value.get("when_to_use"),
                }
    return output


def detect_template_category(
    prompt: str,
    has_reference_images: bool,
    explicit_category: str | None,
    library: dict[str, Any],
) -> str:
    categories = library.get("categories", {})
    if explicit_category:
        if explicit_category not in categories:
            allowed = ", ".join(sorted(categories.keys()))
            raise SystemExit(f"Unknown template category '{explicit_category}'. Allowed: {allowed}")
        return explicit_category

    lower = prompt.lower()
    if has_reference_images or any(
        token in lower
        for token in (
            "reference",
            "preserve",
            "same subject",
            "background replacement",
            "style transfer",
            "图生图",
            "参考图",
            "保留",
            "换背景",
            "风格迁移",
        )
    ):
        return "editing-reference"

    if any(
        token in lower
        for token in (
            "mind map",
            "mindmap",
            "infographic",
            "comic infographic",
            "tutorial poster",
            "process poster",
            "\u8111\u56fe",
            "\u4fe1\u606f\u56fe",
            "\u6d41\u7a0b\u56fe",
            "\u6f2b\u753b\u8111\u56fe",
            "\u6f2b\u753b\u6d41\u7a0b\u56fe",
            "\u6f2b\u753b\u98ce",
        )
    ):
        return "comic-infographic-mindmap"

    if any(
        token in lower
        for token in (
            "product",
            "ecommerce",
            "packaging",
            "catalog",
            "sku",
            "商品",
            "电商",
            "主图",
            "详情页",
            "包装",
            "产品",
        )
    ):
        return "product-ecommerce"

    if any(
        token in lower
        for token in (
            "illustration",
            "character",
            "anime",
            "mascot",
            "concept art",
            "插画",
            "角色",
            "二次元",
            "吉祥物",
            "概念图",
            "设定图",
        )
    ):
        return "illustration-character"

    return "poster-cover"


def render_template_context(category_key: str, library: dict[str, Any]) -> str:
    categories = library.get("categories", {})
    category = categories.get(category_key, {})
    if not isinstance(category, dict):
        return ""

    lines = [
        f"Selected template category: {category_key}",
        f"Display name: {category.get('display_name', category_key)}",
    ]

    official_rules = library.get("official_rules", [])
    if isinstance(official_rules, list) and official_rules:
        lines.append("Official-style rules:")
        lines.extend(f"- {str(item)}" for item in official_rules)

    for field_name, label in (
        ("when_to_use", "Use when"),
        ("focus", "Category focus"),
        ("examples", "Good examples"),
    ):
        values = category.get(field_name, [])
        if isinstance(values, list) and values:
            lines.append(f"{label}:")
            lines.extend(f"- {str(item)}" for item in values)

    template = category.get("template")
    if isinstance(template, str) and template.strip():
        lines.append("Reusable template:")
        lines.append(template.strip())

    return "\n".join(lines)


def optimizer_should_run(args: argparse.Namespace) -> bool:
    return bool(args.optimizer_model) and not args.no_llm_optimizer


def strip_markdown_fences(text: str) -> str:
    cleaned = text.strip()
    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned)
    cleaned = re.sub(r"\s*```$", "", cleaned)
    return cleaned.strip()


def extract_json_object(text: str) -> dict[str, Any] | None:
    cleaned = strip_markdown_fences(text)
    try:
        parsed = json.loads(cleaned)
        return parsed if isinstance(parsed, dict) else None
    except json.JSONDecodeError:
        pass

    start = cleaned.find("{")
    end = cleaned.rfind("}")
    if start == -1 or end == -1 or end <= start:
        return None

    try:
        parsed = json.loads(cleaned[start : end + 1])
        return parsed if isinstance(parsed, dict) else None
    except json.JSONDecodeError:
        return None


def extract_chat_text(response_json: dict[str, Any]) -> str:
    choices = response_json.get("choices")
    if not isinstance(choices, list) or not choices:
        raise RuntimeError(
            f"Chat response did not contain choices[]: {json.dumps(response_json, ensure_ascii=False)}"
        )

    first = choices[0]
    if not isinstance(first, dict):
        raise RuntimeError(f"Unexpected chat choice format: {first!r}")

    message = first.get("message")
    if not isinstance(message, dict):
        raise RuntimeError(f"Chat response did not contain a message object: {first!r}")

    content = message.get("content")
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts: list[str] = []
        for item in content:
            if isinstance(item, dict):
                if item.get("type") == "text" and isinstance(item.get("text"), str):
                    parts.append(item["text"])
                elif isinstance(item.get("content"), str):
                    parts.append(item["content"])
        if parts:
            return "\n".join(parts)

    raise RuntimeError(
        f"Chat message content format is not supported: {json.dumps(message, ensure_ascii=False)}"
    )


def build_optimizer_system_prompt() -> str:
    return (
        "You optimize prompts for Doubao Seedream image generation. "
        "Preserve the user's intent exactly while improving clarity, scene description, "
        "composition, lighting, palette, and hard constraints. "
        "Prefer natural language over keyword stuffing. "
        "If reference images are involved, explicitly preserve the required identity, geometry, or layout cues. "
        "Return strict JSON only with keys final_prompt, template_category, and improvements. "
        "Do not include markdown fences."
    )


def build_optimizer_messages(
    original_prompt: str,
    normalized_prompt: str,
    category_key: str,
    template_context: str,
    optimizer_images: list[str],
) -> list[dict[str, Any]]:
    language_instruction = (
        "Write the final optimized prompt in Chinese."
        if contains_cjk(original_prompt)
        else "Write the final optimized prompt in English."
    )
    text_block = "\n".join(
        [
            language_instruction,
            f"Reference image count: {len(optimizer_images)}",
            "Original user brief:",
            original_prompt,
            "",
            "Current normalized draft:",
            normalized_prompt,
            "",
            "Managed template resource guidance:",
            template_context,
            "",
            "Requirements:",
            "- Keep the prompt concise but production-ready.",
            "- Preserve exact image text only when the user explicitly requested text.",
            "- Include no watermark unless the user explicitly asked for one.",
            "- Do not invent extra subjects or scenes that change the core request.",
            f"- Use template category: {category_key}.",
        ]
    )

    if not optimizer_images:
        return [
            {"role": "system", "content": build_optimizer_system_prompt()},
            {"role": "user", "content": text_block},
        ]

    content = [{"type": "text", "text": text_block}]
    for image in optimizer_images:
        content.append({"type": "image_url", "image_url": {"url": image}})
    return [
        {"role": "system", "content": build_optimizer_system_prompt()},
        {"role": "user", "content": content},
    ]


def optimize_prompt_with_llm(
    args: argparse.Namespace,
    original_prompt: str,
    normalized_prompt: str,
    image_inputs: list[str],
    library: dict[str, Any],
) -> dict[str, Any]:
    category_key = detect_template_category(
        prompt=original_prompt,
        has_reference_images=bool(image_inputs),
        explicit_category=args.optimizer_template_category,
        library=library,
    )
    template_context = render_template_context(category_key, library)
    optimizer_endpoint = normalize_endpoint_with_suffix(
        raw_endpoint=args.optimizer_endpoint,
        raw_base_url=args.optimizer_base_url,
        env_endpoint=os.getenv("DOUBAO_PROMPT_OPTIMIZER_ENDPOINT"),
        env_base_url=os.getenv("DOUBAO_PROMPT_OPTIMIZER_BASE_URL"),
        suffix="/chat/completions",
    )
    optimizer_api_key = resolve_api_key_from_candidates(
        explicit=args.optimizer_api_key,
        candidates=OPTIMIZER_API_KEY_ENV_CANDIDATES,
        error_message=(
            "No optimizer API key found. Set DOUBAO_PROMPT_OPTIMIZER_API_KEY, DOUBAO_IMAGE_API_KEY, "
            "ARK_API_KEY, or LAS_API_KEY, or pass --optimizer-api-key."
        ),
    )

    optimizer_images = []
    if args.optimizer_use_images and image_inputs:
        optimizer_images = resolve_reference_images(image_inputs, "data-uri")

    payload = {
        "model": args.optimizer_model,
        "messages": build_optimizer_messages(
            original_prompt=original_prompt,
            normalized_prompt=normalized_prompt,
            category_key=category_key,
            template_context=template_context,
            optimizer_images=optimizer_images,
        ),
        "temperature": args.optimizer_temperature,
    }

    response_json = post_json(optimizer_endpoint, optimizer_api_key, payload, args.optimizer_timeout)
    raw_content = extract_chat_text(response_json)
    parsed = extract_json_object(raw_content)

    if parsed and isinstance(parsed.get("final_prompt"), str) and parsed["final_prompt"].strip():
        improvements = parsed.get("improvements", [])
        if not isinstance(improvements, list):
            improvements = []
        return {
            "used": True,
            "model": args.optimizer_model,
            "endpoint": optimizer_endpoint,
            "template_category": str(parsed.get("template_category") or category_key).strip()
            or category_key,
            "final_prompt": parsed["final_prompt"].strip(),
            "improvements": [str(item).strip() for item in improvements if str(item).strip()],
            "raw_content": raw_content,
        }

    fallback_prompt = strip_markdown_fences(raw_content)
    if fallback_prompt:
        return {
            "used": True,
            "model": args.optimizer_model,
            "endpoint": optimizer_endpoint,
            "template_category": category_key,
            "final_prompt": fallback_prompt,
            "improvements": [],
            "raw_content": raw_content,
        }

    raise RuntimeError("Prompt optimizer returned an empty result.")


def build_payload(
    args: argparse.Namespace,
    prompt: str,
    resolved_images: list[str],
) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "model": args.model,
        "prompt": prompt,
        "response_format": args.response_format,
    }

    if args.size:
        payload["size"] = args.size
    if args.seed is not None:
        payload["seed"] = args.seed
    if args.guidance_scale is not None:
        payload["guidance_scale"] = args.guidance_scale
    if args.watermark == "on":
        payload["watermark"] = True
    elif args.watermark == "off":
        payload["watermark"] = False
    if resolved_images:
        payload["image"] = resolved_images[0] if len(resolved_images) == 1 else resolved_images
    if args.sequential_image_generation:
        payload["sequential_image_generation"] = args.sequential_image_generation
    if args.max_images is not None:
        payload["sequential_image_generation_options"] = {"max_images": args.max_images}

    return payload


def post_json(endpoint: str, api_key: str, payload: dict[str, Any], timeout: int) -> dict[str, Any]:
    request = Request(
        endpoint,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "codex-doubao-imagegen/1.1",
        },
        method="POST",
    )

    try:
        with urlopen(request, timeout=timeout) as response:
            body = response.read().decode("utf-8")
    except HTTPError as exc:
        error_body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code} from image API: {error_body}") from exc
    except URLError as exc:
        raise RuntimeError(f"Failed to reach image API: {exc}") from exc

    try:
        return json.loads(body)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"Image API returned non-JSON content: {body[:500]}") from exc


def decode_image_response(
    response_json: dict[str, Any],
    timeout: int,
) -> tuple[bytes, str | None, str | None]:
    items = response_json.get("data")
    if not isinstance(items, list) or not items:
        raise RuntimeError(
            f"Image API response did not contain data[]: {json.dumps(response_json, ensure_ascii=False)}"
        )

    first = items[0]
    if not isinstance(first, dict):
        raise RuntimeError(f"Unexpected image item format: {first!r}")

    revised_prompt = first.get("revised_prompt")

    if isinstance(first.get("b64_json"), str):
        try:
            binary = base64.b64decode(first["b64_json"], validate=True)
        except binascii.Error as exc:
            raise RuntimeError("Image API returned invalid base64 image data.") from exc
        return binary, None, revised_prompt

    image_url = first.get("url")
    if isinstance(image_url, str) and image_url:
        request = Request(
            image_url,
            headers={"User-Agent": "codex-doubao-imagegen/1.1"},
            method="GET",
        )
        try:
            with urlopen(request, timeout=timeout) as response:
                binary = response.read()
        except HTTPError as exc:
            raise RuntimeError(f"Failed to download generated image: HTTP {exc.code}") from exc
        except URLError as exc:
            raise RuntimeError(f"Failed to download generated image: {exc}") from exc
        return binary, image_url, revised_prompt

    raise RuntimeError(
        f"Image API response did not include b64_json or url: {json.dumps(first, ensure_ascii=False)}"
    )


def write_metadata(
    path: Path,
    payload: dict[str, Any],
    response_json: dict[str, Any],
    endpoint: str,
    input_prompt: str,
    normalized_prompt: str,
    final_prompt: str,
    prompt_rewritten: bool,
    resolved_images: list[str],
    optimizer_info: dict[str, Any],
) -> Path:
    metadata_path = path.with_suffix(f"{path.suffix}.metadata.json")
    metadata = {
        "saved_path": str(path),
        "endpoint": endpoint,
        "input_prompt": input_prompt,
        "normalized_prompt": normalized_prompt,
        "final_prompt": final_prompt,
        "prompt_rewritten": prompt_rewritten,
        "reference_images_count": len(resolved_images),
        "optimizer": optimizer_info,
        "request": payload,
        "response": response_json,
        "saved_at": datetime.now().isoformat(timespec="seconds"),
    }
    metadata_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
    return metadata_path


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    template_library = load_template_library(args.template_library)
    if args.list_template_categories:
        print(json.dumps(list_template_categories(template_library), ensure_ascii=False, indent=2))
        return 0

    input_prompt = read_prompt(args)
    resolved_images = resolve_reference_images(args.image, args.image_encoding)
    normalized_prompt, prompt_rewritten = normalize_prompt(
        input_prompt,
        has_reference_images=bool(resolved_images),
        auto_rewrite=args.auto_rewrite,
    )
    optimizer_info: dict[str, Any] = {
        "used": False,
        "model": None,
        "endpoint": None,
        "template_category": detect_template_category(
            prompt=input_prompt,
            has_reference_images=bool(args.image),
            explicit_category=args.optimizer_template_category,
            library=template_library,
        ),
        "improvements": [],
        "raw_content": None,
        "error": None,
    }
    final_prompt = normalized_prompt

    if optimizer_should_run(args):
        try:
            optimizer_result = optimize_prompt_with_llm(
                args=args,
                original_prompt=input_prompt,
                normalized_prompt=normalized_prompt,
                image_inputs=args.image,
                library=template_library,
            )
            optimizer_info.update(optimizer_result)
            final_prompt = optimizer_result["final_prompt"]
        except Exception as exc:
            optimizer_info["error"] = str(exc)

    endpoint = normalize_endpoint_with_suffix(
        raw_endpoint=args.endpoint,
        raw_base_url=args.base_url,
        env_endpoint=os.getenv("DOUBAO_IMAGE_ENDPOINT"),
        env_base_url=os.getenv("DOUBAO_IMAGE_BASE_URL"),
        suffix="/images/generations",
    )
    payload = build_payload(args, final_prompt, resolved_images)
    output_stub = build_output_stub(args, final_prompt)

    if args.dry_run:
        preview_path = finalize_output_path(output_stub, ".png", args.overwrite)
        print(
            json.dumps(
                {
                    "endpoint": endpoint,
                    "input_prompt": input_prompt,
                    "normalized_prompt": normalized_prompt,
                    "final_prompt": final_prompt,
                    "prompt_rewritten": prompt_rewritten,
                    "optimizer": optimizer_info,
                    "reference_images_count": len(resolved_images),
                    "payload": payload,
                    "output_preview": str(preview_path),
                },
                ensure_ascii=False,
                indent=2,
            )
        )
        return 0

    api_key = resolve_api_key(args.api_key)
    response_json = post_json(endpoint, api_key, payload, args.timeout)
    image_bytes, image_url, revised_prompt = decode_image_response(response_json, args.timeout)
    extension = detect_extension(image_bytes, image_url)
    output_path = finalize_output_path(output_stub, extension, args.overwrite)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(image_bytes)

    metadata_path = None
    if args.write_metadata:
        metadata_path = write_metadata(
            output_path,
            payload,
            response_json,
            endpoint,
            input_prompt,
            normalized_prompt,
            final_prompt,
            prompt_rewritten,
            resolved_images,
            optimizer_info,
        )

    result = {
        "saved_path": str(output_path),
        "model": args.model,
        "endpoint": endpoint,
        "response_format": args.response_format,
        "input_prompt": input_prompt,
        "normalized_prompt": normalized_prompt,
        "final_prompt": final_prompt,
        "prompt_rewritten": prompt_rewritten,
        "optimizer": {
            "used": optimizer_info.get("used"),
            "model": optimizer_info.get("model"),
            "endpoint": optimizer_info.get("endpoint"),
            "template_category": optimizer_info.get("template_category"),
            "improvements": optimizer_info.get("improvements"),
            "error": optimizer_info.get("error"),
        },
        "reference_images_count": len(resolved_images),
        "revised_prompt": revised_prompt,
        "source_url": image_url,
        "metadata_path": str(metadata_path) if metadata_path else None,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
