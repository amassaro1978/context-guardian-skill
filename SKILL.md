---
name: context-guardian
description: v2.0 - Cross-session context monitoring! Automatically monitor ALL active sessions and seamlessly transfer when approaching limits. Prevents background cron failures and context overflow across any session. Use for preventing context overflow, preserving work continuity, and maintaining conversation flow across session boundaries. Triggers when ANY session reaches 75-85% capacity.
---

# Context Guardian v2.0

Seamlessly manage OpenClaw session context limits by monitoring ALL active sessions, detecting overflow risks across background/cron jobs, and automatically transferring to fresh sessions with full memory persistence.

## 🆕 v2.0 Upgrade: Cross-Session Monitoring

**MAJOR ENHANCEMENT**: Now monitors ALL sessions simultaneously via `sessions_list` instead of just current session. Prevents silent failures in background cron jobs and secondary sessions.

## Core Capabilities

### 1. Context Monitoring
- Check session context usage via `session_status`
- Alert at 75% capacity (warning)
- Auto-trigger transfer at 85% capacity (critical)
- Monitor during heartbeats and on-demand

### 2. Smart Session Transfer
- Capture current work state and active context
- Spawn new session with preserved memory
- Transfer critical information seamlessly
- Maintain conversation continuity

### 3. Memory Preservation
- Save current work to daily memory files
- Create session transition summary
- Preserve project context and decisions
- Update MEMORY.md with key insights

### 4. User Communication
- Clear notifications about transfers
- Status updates during process
- Minimal disruption to workflow
- Transparent operation

## Quick Start

**Manual trigger:**
```
Use context-guardian to check my session status and handle any needed transfers
```

**Automatic monitoring:**
The skill integrates with heartbeat monitoring to check context levels periodically.

## Workflow Decision Tree

```
Check Context Usage
├── < 75% → Continue normally
├── 75-84% → Warning alert + memory save
└── ≥ 85% → Auto-transfer sequence
    ├── 1. Capture work state
    ├── 2. Save to memory files  
    ├── 3. Create transfer summary
    ├── 4. Spawn new session
    └── 5. Transfer control
```

## Transfer Protocol

### Pre-Transfer Checklist
1. **Work State Capture**
   - Current project status
   - Active decisions and context
   - Pending tasks or actions
   - Important conversation threads

2. **Memory Persistence**
   - Update today's memory file
   - Save work summaries 
   - Preserve critical insights
   - Update MEMORY.md if main session

3. **Session Preparation**
   - Create transfer summary
   - Package context for new session
   - Prepare handoff message

### Transfer Execution
```python
# Use the context monitoring script
scripts/context_monitor.py --check --transfer-if-needed
```

### Post-Transfer
- Alert user about successful transfer
- Provide new session context
- Continue work seamlessly

## Resources

### scripts/
**context_monitor.py** - Core monitoring and transfer logic
- Check context usage levels
- Trigger transfer sequences
- Handle session spawning
- Manage memory persistence

### references/
**transfer_protocol.md** - Detailed memory preservation and session handoff procedures
**context_thresholds.md** - Configuration for warning and transfer trigger points

## Integration Points

### Heartbeat Integration
Add context checks to `HEARTBEAT.md`:
```markdown
## Context Monitoring
Every 4th heartbeat, check context usage:
- Use context-guardian to monitor session limits
- Auto-transfer if approaching 85% capacity
```

### Cron Integration
For time-based monitoring:
```json
{
  "schedule": {"kind": "every", "everyMs": 600000},
  "payload": {"kind": "systemEvent", "text": "Context Guardian: Check session context usage and transfer if needed"},
  "sessionTarget": "main"
}
```

### Manual Triggers
- `Check my context status`
- `Transfer to new session if needed`
- `Force session transfer with memory preservation`

## Best Practices

1. **Proactive Monitoring** - Don't wait for 100% context usage
2. **Memory First** - Always save state before transfers  
3. **Clear Communication** - Keep user informed of process
4. **Seamless Handoff** - Minimize disruption to workflow
5. **Context Awareness** - Preserve important conversation elements

## Troubleshooting

**Transfer fails**: Check session spawning permissions and memory file access
**Memory loss**: Ensure daily memory files are updated before transfer
**Notification issues**: Verify user communication channels are working

This skill solves the context limitation problem by making session management invisible and automatic while preserving all critical information.