# 0952F_R10 Agent Render Blocks Input Contract

## Status

```text
stage_id=0952F_R10_AGENT_RENDER_BLOCKS_INPUT_CONTRACT
contract_status=READY_FOR_REVIEW
final_status=CONTRACT_PASS
recommended_next_stage=0952F_R11_AGENT_RENDER_BLOCKS_INPUT_FIXTURE_CONTRACT
task_type=contract_only
frontend_business_files_modified=false
backend_runtime_modified=false
endpoint_created=false
provider_called=false
real_runtime_executed=false
memory_read=false
memory_write=false
feishu_write=false
formal_scoring=false
formal_export=false
server_deploy=false
student_data_processed=false
```

R10 defines what an Agent is allowed to output when it wants the Workbench to render `render_blocks`. It does not apply the contract to runtime, does not change the frontend or backend, and does not make the backend produce native `render_blocks`.

## Inherited Evidence

- R6 established the Workbench render block registry contract.
- R7 added additive readonly frontend support for `render_blocks`.
- R8 passed readonly Node DOM smoke.
- R9 sealed the readonly block rendering chain and explicitly kept it non-production.

## Agent Output Shape

The Agent may output a JSON ViewModel with this top-level shape:

```json
{
  "render_blocks": {
    "schema_version": "agent_render_blocks.v1",
    "source_contract": "0952F_R10_AGENT_RENDER_BLOCKS_INPUT_CONTRACT",
    "target": "right_workspace",
    "mode": "readonly_preview",
    "blocks": [],
    "compatibility": {
      "card_updates_preserved": true,
      "legacy_card_allowed": true,
      "card_grid_allowed": true
    },
    "safety": {
      "teacher_review_required": true,
      "safe_markdown_only": true,
      "raw_html_allowed": false,
      "dom_output_allowed": false,
      "script_allowed": false,
      "style_allowed": false,
      "iframe_allowed": false,
      "svg_allowed": false,
      "javascript_url_allowed": false,
      "endpoint_config_allowed": false,
      "provider_config_allowed": false,
      "provider_call_allowed": false,
      "runtime_mutation_allowed": false,
      "memory_read_allowed": false,
      "memory_write_allowed": false,
      "feishu_write_allowed": false,
      "formal_scoring_allowed": false,
      "formal_export_allowed": false,
      "server_deploy_allowed": false
    }
  }
}
```

`render_blocks.blocks[]` must be an ordered array of JSON objects. The Agent must not output DOM nodes, JavaScript, CSS, endpoint configuration, provider configuration, tokens, or direct render instructions.

## Block Type Whitelist

Only these `block.type` values are allowed:

```text
heading
paragraph
markdown
list
table
evidence
review_gate
action_bar
legacy_card
card_grid
debug
```

Unknown block types must be downgraded by the receiver to `debug` or `review_gate`. Unknown blocks must not interrupt rendering and must not execute.

## Global Block Fields

Every block must include:

| Field | Required | Notes |
| --- | --- | --- |
| `block_id` | yes | Stable id within one Agent response. |
| `type` | yes | One whitelisted block type. |
| `status` | yes | `draft`, `pending_review`, `accepted_local`, `rejected_local`, `locked_local`, or `debug_only`. |
| `source` | yes | JSON source pointer, never endpoint/provider config. |
| `warnings` | yes | Array of visible safety or context warnings. Empty array allowed. |
| `teacher_confirmation_required` | yes | Must be true for teacher-facing draft output except debug-only blocks. |

Every block may include:

```text
title
subtitle
metadata
actions
```

Every block must not include:

```text
raw_html
html
unsafe_html
script
style
iframe
svg
onload
onclick
onerror
onmouseover
javascript:
custom_css
custom_js
dom
jsx
component
endpoint_config
provider_config
api_key
secret
token
database_write
memory_write
feishu_write
formal_scoring
formal_export
deploy
```

Any key starting with `on` and followed by an event-like name is forbidden.

## Block Schemas

### heading

Minimum fields:

```json
{
  "block_id": "heading:intro",
  "type": "heading",
  "level": 2,
  "title": "本次备课概览",
  "status": "pending_review",
  "source": {"kind": "agent_summary"},
  "warnings": [],
  "teacher_confirmation_required": true
}
```

Allowed optional fields: `subtitle`, `anchor`.

Forbidden fields: `content`, `markdown`, `html`, `raw_html`.

### paragraph

Minimum fields:

```json
{
  "block_id": "paragraph:summary",
  "type": "paragraph",
  "text": "这里是只读说明。",
  "status": "pending_review",
  "source": {"kind": "agent_summary"},
  "warnings": [],
  "teacher_confirmation_required": true
}
```

Allowed optional fields: `title`, `tone`, `metadata`.

Forbidden fields: `html`, `raw_html`, `markdown_html`.

### markdown

Minimum fields:

```json
{
  "block_id": "markdown:plan",
  "type": "markdown",
  "content_format": "safe_markdown",
  "markdown": "**只读草稿**\\n\\n- 等待老师确认",
  "status": "pending_review",
  "source": {"kind": "agent_summary"},
  "warnings": [],
  "teacher_confirmation_required": true
}
```

Allowed optional fields: `title`, `safe_markdown_profile`, `metadata`.

Forbidden fields: `html`, `raw_html`, `script`, `style`, `iframe`, `svg`, `javascript_url`, `custom_css`, `custom_js`.

Markdown must go through safe markdown rendering. HTML passthrough is not allowed.

### list

Minimum fields:

```json
{
  "block_id": "list:steps",
  "type": "list",
  "ordered": false,
  "items": [{"text": "第一项"}],
  "status": "pending_review",
  "source": {"kind": "agent_plan"},
  "warnings": [],
  "teacher_confirmation_required": true
}
```

Allowed optional item fields: `title`, `text`, `status`, `source_ref`.

Forbidden item fields: `html`, `raw_html`, `script`, `style`, event handlers.

### table

Minimum fields:

```json
{
  "block_id": "table:checks",
  "type": "table",
  "columns": [{"key": "item", "label": "项目"}, {"key": "status", "label": "状态"}],
  "rows": [{"item": "任务单", "status": "待确认"}],
  "status": "pending_review",
  "source": {"kind": "agent_table"},
  "warnings": [],
  "teacher_confirmation_required": true
}
```

Allowed optional fields: `caption`, `row_limit`, `metadata`.

Forbidden fields: cell-level HTML, raw HTML, script, style, iframe, svg.

### evidence

Minimum fields:

```json
{
  "block_id": "evidence:context",
  "type": "evidence",
  "title": "依据",
  "items": [{"title": "当前课题", "summary": "来自本轮上下文。"}],
  "status": "pending_review",
  "source": {"kind": "runtime_state_summary"},
  "warnings": [],
  "teacher_confirmation_required": true
}
```

Allowed optional item fields: `source_ref`, `confidence`, `status`.

Forbidden fields: hidden data, raw student data, endpoint pointers, provider traces.

### review_gate

Minimum fields:

```json
{
  "block_id": "review_gate:teacher",
  "type": "review_gate",
  "title": "教师确认",
  "message": "确认前不会进入成果包。",
  "blocking_reasons": [],
  "warnings": [],
  "status": "pending_review",
  "source": {"kind": "safety_gate"},
  "teacher_confirmation_required": true
}
```

Allowed optional fields: `severity`, `next_questions`.

Forbidden fields: write approval, deploy approval, scoring approval.

### action_bar

Minimum fields:

```json
{
  "block_id": "action_bar:unit_brief",
  "type": "action_bar",
  "actions": [
    {"action_id": "accept_local", "action_type": "accept", "label": "记录采用", "target_block_id": "markdown:plan"}
  ],
  "status": "pending_review",
  "source": {"kind": "agent_action_suggestions"},
  "warnings": [],
  "teacher_confirmation_required": true
}
```

Allowed action types:

```text
accept
refine
ask_followup
regenerate
lock
unlock
reject
restore
fill_context
defer
mark_pending
```

An action may only describe dry-run intent. It must not request database write, Feishu write, provider call, memory mutation, scoring, export, deploy, endpoint creation, or candidate activation.

### legacy_card

Minimum fields:

```json
{
  "block_id": "legacy_card:activity_2_candidate",
  "type": "legacy_card",
  "card_update": {
    "card_id": "activity_2_candidate",
    "teacher_title": "活动二预览",
    "teacher_summary": "等待老师确认。",
    "candidate_text": "只读候选内容。",
    "status": "pending_review"
  },
  "status": "pending_review",
  "source": {"kind": "card_updates"},
  "warnings": [],
  "teacher_confirmation_required": true
}
```

Allowed optional fields: `title`, `metadata`.

Forbidden fields: custom component, raw HTML, custom CSS/JS, endpoint config.

### card_grid

Minimum fields:

```json
{
  "block_id": "card_grid:compat",
  "type": "card_grid",
  "title": "兼容卡片组",
  "cards": [{"type": "legacy_card", "block_id": "legacy_card:one"}],
  "status": "pending_review",
  "source": {"kind": "card_updates"},
  "warnings": [],
  "teacher_confirmation_required": true
}
```

Allowed optional fields: `layout`, `metadata`.

Forbidden fields: embedded DOM, component factories, raw HTML.

### debug

Minimum fields:

```json
{
  "block_id": "debug:unknown",
  "type": "debug",
  "message": "未知 block 已降级。",
  "status": "debug_only",
  "source": {"kind": "normalization"},
  "warnings": ["unknown_block_type"],
  "teacher_confirmation_required": false
}
```

Debug must be teacher-safe. It must not expose secrets, tokens, provider traces, endpoint config, or raw student data.

## Relationship To card_updates

`card_updates` remains valid and must not be deprecated by R10. A runtime may continue returning only `card_updates`. If an Agent also returns `render_blocks`, old cards must remain compatible:

- one `card_updates[]` item may map to `legacy_card`
- multiple `card_updates[]` items may map to `card_grid`
- `can_render_card_updates=true` remains meaningful
- `can_render_blocks=true` is additive readonly

## Failure And Downgrade Rules

If an Agent emits malformed or unknown block data, the receiver should:

1. render valid blocks in order
2. downgrade unknown block types to `debug`
3. use `review_gate` for teacher-visible blocking issues
4. never execute unknown content
5. never stop the whole workspace render because one block is malformed

## Explicit Ban

The Agent must output JSON ViewModel only. It must not output:

- DOM nodes
- JavaScript
- CSS
- JSX
- raw HTML
- endpoint configuration
- provider configuration
- memory read/write instructions
- Feishu writeback instructions
- scoring/export/deploy instructions
- real student data dumps

## R10 Boundary

R10 is contract only. It does not let backend runtime natively generate `render_blocks`, does not connect providers, and does not promote any candidate block into active runtime.
