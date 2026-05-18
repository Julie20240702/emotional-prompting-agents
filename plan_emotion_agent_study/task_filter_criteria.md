# Task Filter Criteria

## Inclusion
- Multi-step (>=3 actions)
- Has verifiable outcome
- Can trigger planning / search-verification / tool-use / feedback-driven execution
- Has usable trace or tool log

## Exclusion
- Single-step lookup only
- Ambiguous success criteria
- Requires unavailable permissions/data
- Too noisy to attribute behavior to emotion prompt

## Scoring
- multi_step: 1/0
- verifiable: 1/0
- tool_or_search: 1/0
- feedback_loop: 1/0
- traceable: 1/0

## Rule
- Include if total >= 4/5
