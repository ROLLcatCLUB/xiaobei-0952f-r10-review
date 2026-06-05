# Xiaobei 0952F_R10 Review Package

This repository is a clean GitHub review area for:

`0952F_R10_AGENT_RENDER_BLOCKS_INPUT_CONTRACT`

It is contract-only. It defines how an Agent may output `render_blocks` as JSON ViewModel and does not implement runtime generation.

## Review Entry Points

- `docs/foundation/agent_render_blocks_input_contract_0952F_R10.md`
- `docs/foundation/agent_render_blocks_input_contract_0952F_R10.json`
- `docs/audit/agent_render_blocks_input_contract_0952F_R10_report.md`
- `docs/audit_packages/agent_render_blocks_input_contract_0952F_R10_manifest.json`
- `docs/audit_packages/agent_render_blocks_input_contract_0952F_R10.zip`
- `scripts/validate_agent_render_blocks_input_contract_0952F_R10.py`

## Local Validation

```text
python -m py_compile scripts/validate_agent_render_blocks_input_contract_0952F_R10.py
python scripts/validate_agent_render_blocks_input_contract_0952F_R10.py
python scripts/validate_agent_render_blocks_input_contract_0952F_R10.py --root .
```

Expected marker:

```text
ALL_0952F_R10_AGENT_RENDER_BLOCKS_INPUT_CONTRACT_CHECKS_OK
```

## Safety Note

This review area intentionally excludes `.env`, tokens, secrets, provider config, memory data, Feishu credentials, and real student data.
