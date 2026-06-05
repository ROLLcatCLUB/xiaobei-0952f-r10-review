# 0952F_R10 Agent Render Blocks Input Contract Report

stage_id=0952F_R10_AGENT_RENDER_BLOCKS_INPUT_CONTRACT

task_type=contract_only

final_status=CONTRACT_PASS

recommended_next_stage=0952F_R11_AGENT_RENDER_BLOCKS_INPUT_FIXTURE_CONTRACT

## Scope

R10 defines the Agent JSON ViewModel contract for `render_blocks`. It does not implement runtime output, does not modify frontend business files, and does not modify backend runtime.

R10 did not:

- modify frontend business files
- modify backend runtime
- create endpoint
- connect provider
- execute true runtime
- read or write memory
- connect Feishu
- perform formal scoring
- perform formal export
- deploy server
- read real student data
- create a completed artifact package editor
- upgrade `action_bar` to real write behavior

## Evidence Read

R10 is based on:

- R6 render block registry contract: CONTRACT_PASS
- R7 additive readonly apply: PASS
- R8 readonly Node DOM smoke: PASS
- R9 readonly seal: SEALED
- current frontend registry anchor: `workbench_dynamic_cards_v1.js`
- current runtime client anchor: `workbench_agent_runtime_client_v1.js`

## Contract Summary

R10 defines:

1. Agent output top-level `render_blocks` JSON ViewModel structure.
2. Block type whitelist: `heading`, `paragraph`, `markdown`, `list`, `table`, `evidence`, `review_gate`, `action_bar`, `legacy_card`, `card_grid`, `debug`.
3. Minimum fields, optional fields, and forbidden fields for every block type.
4. Agent ban on raw HTML, script, style, iframe, svg, `on*` events, and `javascript:` URLs.
5. `markdown` must use `safe_markdown`; HTML passthrough is forbidden.
6. `action_bar` may only describe dry-run actions and must not trigger real writes.
7. `card_updates` remains valid and can map to `legacy_card` or `card_grid`.
8. Agent output must be JSON ViewModel only, not DOM/JS/CSS/endpoint/provider config.
9. Unknown or malformed blocks must downgrade to `debug` or `review_gate` and must not interrupt rendering.
10. R10 does not make backend runtime natively generate `render_blocks`.

## Safety Boundary

R10 keeps these false:

- provider_called=false
- real_runtime_executed=false
- memory_read=false
- memory_write=false
- feishu_write=false
- formal_scoring=false
- formal_export=false
- endpoint_created=false
- server_deploy=false
- student_data_processed=false

## Validation

Expected commands:

```text
python -m py_compile scripts/validate_agent_render_blocks_input_contract_0952F_R10.py
python scripts/validate_agent_render_blocks_input_contract_0952F_R10.py
python scripts/validate_agent_render_blocks_input_contract_0952F_R10.py --root D:\Documents\SmartEdu\xiaobei-core
```

Expected marker:

```text
ALL_0952F_R10_AGENT_RENDER_BLOCKS_INPUT_CONTRACT_CHECKS_OK
```
