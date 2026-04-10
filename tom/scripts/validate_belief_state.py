#!/usr/bin/env python3
"""
Deterministic validation for ToM belief states.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


ALLOWED_NEXT_ACTIONS = {"answer", "clarify", "act"}
ALLOWED_RISK_LEVELS = {"low", "medium", "high"}


def load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8-sig") as handle:
        return json.load(handle)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate a ToM belief_state.json file.")
    parser.add_argument("belief_state", help="Path to belief_state.json")
    parser.add_argument(
        "--previous",
        help="Optional previous belief_state.json for cross-turn checks.",
    )
    return parser.parse_args()


def add_issue(bucket: list[str], message: str) -> None:
    bucket.append(message)


def validate_required_keys(state: dict, errors: list[str]) -> None:
    required = {
        "observations",
        "confirmed_facts",
        "hypotheses",
        "rejected_hypotheses",
        "open_questions",
        "next_action",
        "stop_decision",
    }
    missing = sorted(required - set(state.keys()))
    for key in missing:
        add_issue(errors, f"Missing required top-level key: {key}")


def collect_observation_ids(state: dict, errors: list[str]) -> set[str]:
    ids: set[str] = set()
    for index, item in enumerate(state.get("observations", []), start=1):
        obs_id = item.get("id")
        if not obs_id or not isinstance(obs_id, str):
            add_issue(errors, f"Observation #{index} is missing a string id.")
            continue
        if obs_id in ids:
            add_issue(errors, f"Duplicate observation id: {obs_id}")
        ids.add(obs_id)
    return ids


def validate_evidence_lists(
    state: dict,
    observation_ids: set[str],
    errors: list[str],
) -> None:
    for section_name in ("confirmed_facts", "hypotheses"):
        for index, item in enumerate(state.get(section_name, []), start=1):
            evidence = item.get("evidence")
            if not isinstance(evidence, list) or not evidence:
                add_issue(errors, f"{section_name}[{index}] must include a non-empty evidence list.")
                continue
            for ref in evidence:
                if ref not in observation_ids:
                    add_issue(
                        errors,
                        f"{section_name}[{index}] references unknown observation id: {ref}",
                    )


def validate_hypotheses(state: dict, errors: list[str], warnings: list[str]) -> None:
    hypotheses = state.get("hypotheses", [])
    if len(hypotheses) > 3:
        add_issue(errors, "At most 3 active hypotheses are allowed.")

    seen_ids: set[str] = set()
    for index, item in enumerate(hypotheses, start=1):
        hyp_id = item.get("id")
        if not hyp_id or not isinstance(hyp_id, str):
            add_issue(errors, f"hypotheses[{index}] is missing a string id.")
        elif hyp_id in seen_ids:
            add_issue(errors, f"Duplicate hypothesis id: {hyp_id}")
        else:
            seen_ids.add(hyp_id)

        confidence = item.get("confidence")
        if not isinstance(confidence, (int, float)):
            add_issue(errors, f"hypotheses[{index}] must include numeric confidence.")
        elif confidence < 0 or confidence > 1:
            add_issue(errors, f"hypotheses[{index}] confidence must be in [0, 1].")

        risk_level = item.get("risk_if_wrong")
        if risk_level is not None and risk_level not in ALLOWED_RISK_LEVELS:
            add_issue(
                errors,
                f"hypotheses[{index}] risk_if_wrong must be one of {sorted(ALLOWED_RISK_LEVELS)}.",
            )

        if isinstance(confidence, (int, float)) and confidence >= 0.8:
            evidence = item.get("evidence", [])
            if len(evidence) < 2:
                warnings.append(
                    f"hypotheses[{index}] has high confidence but fewer than 2 evidence items."
                )


def validate_next_action(state: dict, errors: list[str]) -> None:
    next_action = state.get("next_action", {})
    action_type = next_action.get("type")
    if action_type not in ALLOWED_NEXT_ACTIONS:
        add_issue(
            errors,
            f"next_action.type must be one of {sorted(ALLOWED_NEXT_ACTIONS)}.",
        )


def validate_stop_decision(state: dict, errors: list[str]) -> None:
    stop_decision = state.get("stop_decision", {})
    should_continue = stop_decision.get("should_continue")
    if not isinstance(should_continue, bool):
        add_issue(errors, "stop_decision.should_continue must be a boolean.")
    if not stop_decision.get("reason"):
        add_issue(errors, "stop_decision.reason must be non-empty.")
    if not stop_decision.get("trigger"):
        add_issue(errors, "stop_decision.trigger must be non-empty.")


def build_hypothesis_map(state: dict) -> dict[str, dict]:
    result: dict[str, dict] = {}
    for item in state.get("hypotheses", []):
        hyp_id = item.get("id")
        if isinstance(hyp_id, str):
            result[hyp_id] = item
    return result


def compare_with_previous(current: dict, previous: dict, warnings: list[str], errors: list[str]) -> None:
    current_map = build_hypothesis_map(current)
    previous_map = build_hypothesis_map(previous)

    for hyp_id, current_item in current_map.items():
        previous_item = previous_map.get(hyp_id)
        if not previous_item:
            continue
        previous_confidence = previous_item.get("confidence")
        current_confidence = current_item.get("confidence")
        if not isinstance(previous_confidence, (int, float)) or not isinstance(current_confidence, (int, float)):
            continue
        previous_evidence = previous_item.get("evidence", [])
        current_evidence = current_item.get("evidence", [])
        if current_confidence > previous_confidence and current_evidence == previous_evidence:
            errors.append(
                f"Hypothesis {hyp_id} increased confidence without adding new evidence."
            )

    current_signature = {
        "next_action": current.get("next_action", {}).get("type"),
        "hypotheses": sorted(current_map.keys()),
    }
    previous_signature = {
        "next_action": previous.get("next_action", {}).get("type"),
        "hypotheses": sorted(previous_map.keys()),
    }
    if current_signature == previous_signature:
        warnings.append(
            "Current action and hypothesis set match the previous state. Check for non-convergence."
        )


def main() -> int:
    args = parse_args()
    belief_state_path = Path(args.belief_state).resolve()
    state = load_json(belief_state_path)
    previous = load_json(Path(args.previous).resolve()) if args.previous else None

    errors: list[str] = []
    warnings: list[str] = []

    validate_required_keys(state, errors)
    observation_ids = collect_observation_ids(state, errors)
    validate_evidence_lists(state, observation_ids, errors)
    validate_hypotheses(state, errors, warnings)
    validate_next_action(state, errors)
    validate_stop_decision(state, errors)

    if previous is not None:
        compare_with_previous(state, previous, warnings, errors)

    if errors:
        print("Validation failed:")
        for item in errors:
            print(f"  - {item}")
        if warnings:
            print("Warnings:")
            for item in warnings:
                print(f"  - {item}")
        return 1

    print("Validation passed.")
    if warnings:
        print("Warnings:")
        for item in warnings:
            print(f"  - {item}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
