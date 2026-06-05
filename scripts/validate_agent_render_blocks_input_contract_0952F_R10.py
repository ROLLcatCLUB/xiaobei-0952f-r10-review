#!/usr/bin/env python3
"""Validate 0952F_R10 Agent render_blocks input contract."""

from __future__ import annotations

import argparse
import json
import sys
import zipfile
from pathlib import Path


OK_MARKER = "ALL_0952F_R10_AGENT_RENDER_BLOCKS_INPUT_CONTRACT_CHECKS_OK"
STAGE_ID = "0952F_R10_AGENT_RENDER_BLOCKS_INPUT_CONTRACT"
ZIP_PATH = "docs/audit_packages/agent_render_blocks_input_contract_0952F_R10.zip"
REPO_FILES = {
    "r6_md": "docs/foundation/workbench_render_block_registry_contract_0952F_R6.md",
    "r6_json": "docs/foundation/workbench_render_block_registry_contract_0952F_R6.json",
    "r7_report": "docs/audit/workbench_render_block_registry_readonly_apply_0952F_R7_report.md",
    "r7_result": "docs/foundation/workbench_render_block_registry_readonly_apply_0952F_R7_result.json",
    "r8_report": "docs/audit/workbench_render_block_registry_readonly_smoke_0952F_R8_report.md",
    "r8_result": "docs/foundation/workbench_render_block_registry_readonly_smoke_0952F_R8_result.json",
    "r9_report": "docs/audit/workbench_render_block_registry_readonly_seal_0952F_R9_report.md",
    "r9_result": "docs/foundation/workbench_render_block_registry_readonly_seal_0952F_R9_result.json",
    "dynamic": "frontend/workbench/workbench_dynamic_cards_v1.js",
    "runtime_client": "frontend/workbench/workbench_agent_runtime_client_v1.js",
    "contract_md": "docs/foundation/agent_render_blocks_input_contract_0952F_R10.md",
    "contract_json": "docs/foundation/agent_render_blocks_input_contract_0952F_R10.json",
    "report": "docs/audit/agent_render_blocks_input_contract_0952F_R10_report.md",
    "manifest": "docs/audit_packages/agent_render_blocks_input_contract_0952F_R10_manifest.json",
}
BLOCK_TYPES = [
    "heading",
    "paragraph",
    "markdown",
    "list",
    "table",
    "evidence",
    "review_gate",
    "action_bar",
    "legacy_card",
    "card_grid",
    "debug",
]
FORBIDDEN_TERMS = [
    "raw_html",
    "script",
    "style",
    "iframe",
    "svg",
    "onload",
    "onclick",
    "javascript:",
    "endpoint_config",
    "provider_config",
    "api_key",
    "secret",
    "token",
    "custom_css",
    "custom_js",
]
FALSE_BOUNDARY_KEYS = [
    "frontend_business_files_modified",
    "backend_runtime_modified",
    "endpoint_created",
    "provider_called",
    "real_runtime_executed",
    "memory_read",
    "memory_write",
    "feishu_write",
    "formal_scoring",
    "formal_export",
    "server_deploy",
    "student_data_processed",
    "artifact_package_editor_complete",
    "action_bar_real_write",
    "backend_native_render_blocks_generation_enabled",
]


class ValidationError(Exception):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValidationError(message)


def read_text(path: Path) -> str:
    if not path.exists():
        raise ValidationError(f"missing file: {path}")
    return path.read_text(encoding="utf-8")


def load_json(path: Path) -> dict:
    try:
        return json.loads(read_text(path))
    except json.JSONDecodeError as exc:
        raise ValidationError(f"invalid json: {path}: {exc}") from exc


def validate_repo(root: Path) -> dict:
    for rel in REPO_FILES.values():
        require((root / rel).exists(), f"missing required file: {rel}")

    r6_md = read_text(root / REPO_FILES["r6_md"])
    r6_json = load_json(root / REPO_FILES["r6_json"])
    r7_report = read_text(root / REPO_FILES["r7_report"])
    r7_result = load_json(root / REPO_FILES["r7_result"])
    r8_report = read_text(root / REPO_FILES["r8_report"])
    r8_result = load_json(root / REPO_FILES["r8_result"])
    r9_report = read_text(root / REPO_FILES["r9_report"])
    r9_result = load_json(root / REPO_FILES["r9_result"])
    dynamic = read_text(root / REPO_FILES["dynamic"])
    runtime_client = read_text(root / REPO_FILES["runtime_client"])
    contract_md = read_text(root / REPO_FILES["contract_md"])
    contract_json = load_json(root / REPO_FILES["contract_json"])
    report = read_text(root / REPO_FILES["report"])
    manifest = load_json(root / REPO_FILES["manifest"])

    require("final_status=CONTRACT_PASS" in r6_md, "R6 markdown must be CONTRACT_PASS")
    require(r6_json.get("final_status") == "CONTRACT_PASS", "R6 json must be CONTRACT_PASS")
    require("final_status=PASS" in r7_report and r7_result.get("final_status") == "PASS", "R7 must be PASS")
    require("final_status=PASS" in r8_report and r8_result.get("final_status") == "PASS", "R8 must be PASS")
    require("final_status=SEALED" in r9_report and r9_result.get("final_status") == "SEALED", "R9 must be SEALED")

    require("blockRendererRegistry" in dynamic and "renderBlocks" in dynamic, "frontend registry anchor missing")
    require("can_render_card_updates: true" in runtime_client, "runtime client must preserve can_render_card_updates")
    require("can_render_blocks: true" in runtime_client, "runtime client must declare additive can_render_blocks")

    require("final_status=CONTRACT_PASS" in contract_md, "contract md missing final_status=CONTRACT_PASS")
    require("recommended_next_stage=0952F_R11_AGENT_RENDER_BLOCKS_INPUT_FIXTURE_CONTRACT" in contract_md, "contract md next stage mismatch")
    require("Agent output top-level" in contract_md or "Agent Output Shape" in contract_md, "contract md missing top-level shape")
    require("JSON ViewModel" in contract_md, "contract md must require JSON ViewModel")
    require("safe_markdown" in contract_md, "contract md must require safe_markdown")
    require("HTML passthrough is not allowed" in contract_md, "contract md must ban HTML passthrough")
    require("R10 is contract only" in contract_md, "contract md must state contract-only boundary")
    require("does not let backend runtime natively generate `render_blocks`" in contract_md, "contract md must ban backend native render_blocks generation")
    require("not output DOM nodes" in contract_md, "contract md must ban DOM output")
    require("endpoint configuration" in contract_md and "provider configuration" in contract_md, "contract md must ban endpoint/provider config")

    require(contract_json.get("final_status") == "CONTRACT_PASS", "contract json final_status mismatch")
    require(contract_json.get("recommended_next_stage") == "0952F_R11_AGENT_RENDER_BLOCKS_INPUT_FIXTURE_CONTRACT", "contract json next stage mismatch")
    require(contract_json.get("task_type") == "contract_only", "contract json task_type must be contract_only")
    require(contract_json.get("top_level_shape", {}).get("required_field") == "render_blocks", "contract json top-level field mismatch")
    require(contract_json.get("top_level_shape", {}).get("schema_version") == "agent_render_blocks.v1", "contract json schema version mismatch")
    require(contract_json.get("top_level_shape", {}).get("mode") == "readonly_preview", "contract json mode mismatch")
    for block_type in BLOCK_TYPES:
        require(block_type in contract_md, f"contract md missing block type: {block_type}")
        require(block_type in contract_json.get("allowed_block_types", []), f"contract json missing block type: {block_type}")
        require(block_type in contract_json.get("block_schemas", {}), f"contract json missing block schema: {block_type}")
    for field in ["block_id", "type", "status", "source", "warnings", "teacher_confirmation_required"]:
        require(field in contract_json.get("global_required_block_fields", []), f"contract json missing global field: {field}")
    for term in FORBIDDEN_TERMS:
        require(term in contract_md, f"contract md missing forbidden term: {term}")
        require(term in contract_json.get("global_forbidden_fields", []), f"contract json missing forbidden term: {term}")
    require(contract_json.get("block_schemas", {}).get("markdown", {}).get("required_values", {}).get("content_format") == "safe_markdown", "markdown schema must require safe_markdown")
    require(contract_json.get("block_schemas", {}).get("action_bar", {}).get("effect") == "dry_run_intent_only", "action_bar must be dry-run only")
    require(contract_json.get("compatibility_with_card_updates", {}).get("card_updates_not_deprecated") is True, "card_updates must not be deprecated")
    require(contract_json.get("compatibility_with_card_updates", {}).get("single_card_update_maps_to") == "legacy_card", "single card mapping mismatch")
    require(contract_json.get("compatibility_with_card_updates", {}).get("multiple_card_updates_map_to") == "card_grid", "multi card mapping mismatch")
    require(contract_json.get("failure_policy", {}).get("unknown_block_type") == "downgrade_to_debug_or_review_gate", "unknown block downgrade policy mismatch")
    for key in FALSE_BOUNDARY_KEYS:
        require(contract_json.get("safety_boundaries", {}).get(key) is False, f"safety boundary must be false: {key}")

    require("final_status=CONTRACT_PASS" in report, "report missing final_status=CONTRACT_PASS")
    require("recommended_next_stage=0952F_R11_AGENT_RENDER_BLOCKS_INPUT_FIXTURE_CONTRACT" in report, "report next stage mismatch")
    require("does not implement runtime output" in report, "report must state no runtime output")
    require("does not modify frontend business files" in report, "report must state no frontend changes")
    require("does not modify backend runtime" in report, "report must state no backend changes")
    require("Agent output must be JSON ViewModel only" in report, "report must state JSON-only output")
    require("R10 does not make backend runtime natively generate `render_blocks`" in report, "report must state no backend native render_blocks")

    require(manifest.get("final_status") == "CONTRACT_PASS", "manifest final_status mismatch")
    require(manifest.get("recommended_next_stage") == "0952F_R11_AGENT_RENDER_BLOCKS_INPUT_FIXTURE_CONTRACT", "manifest next stage mismatch")
    require(isinstance(manifest.get("zip_entries"), list) and manifest["zip_entries"], "manifest zip_entries missing")
    return {"repo_validation": "PASS"}


def validate_zip(root: Path) -> dict:
    manifest = load_json(root / REPO_FILES["manifest"])
    zip_path = root / ZIP_PATH
    require(zip_path.exists(), f"ZIP missing: {ZIP_PATH}")
    expected_entries = manifest.get("zip_entries")
    require(isinstance(expected_entries, list) and expected_entries, "manifest zip_entries must be non-empty")
    for entry in expected_entries:
        require(isinstance(entry, str), "zip entry must be a string")
        require("\\" not in entry, f"zip entry contains backslash: {entry}")
        require(not Path(entry).is_absolute(), f"zip entry must be relative: {entry}")
        require(".." not in Path(entry).parts, f"zip entry contains parent path: {entry}")
    with zipfile.ZipFile(zip_path, "r") as zf:
        actual_entries = sorted(info.filename for info in zf.infolist() if not info.is_dir())
    require(actual_entries == sorted(expected_entries), "manifest zip_entries and ZIP contents differ")
    return {"zip_validation": "PASS", "ZIP_PRESENT": True, "ZIP_ENTRY_COUNT": len(actual_entries), "zip_entries": actual_entries}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="repository root")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    try:
        repo_result = validate_repo(root)
        zip_result = validate_zip(root)
    except ValidationError as exc:
        print(f"{STAGE_ID}_CHECK_FAILED: {exc}", file=sys.stderr)
        return 1
    print(json.dumps({**repo_result, **zip_result}, ensure_ascii=False, indent=2))
    print(OK_MARKER)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
