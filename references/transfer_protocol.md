# Session Transfer Protocol

Detailed procedures for seamless session transitions with complete memory preservation.

## Transfer Triggers

### Automatic Triggers
- **Critical threshold (85%)**: Immediate transfer initiated
- **Warning threshold (75%)**: Pre-transfer memory save
- **Failed operations**: When context overflow prevents task completion

### Manual Triggers
- User request for context reset
- Approaching complex multi-step work
- Preparing for resource-intensive tasks

## Pre-Transfer Procedures

### 1. Context Assessment
```python
# Check current session state
session_status = get_session_status()
context_percentage = session_status['contextUsage']['percentage']
used_tokens = session_status['contextUsage']['used']
total_tokens = session_status['contextUsage']['total']
```

### 2. Work State Capture
**Critical Information to Preserve:**
- Current project status and active decisions
- Pending tasks and action items  
- Important conversation context
- Recent file modifications
- User preferences and settings
- Error states or debugging context

**File Scanning Priority:**
1. Recently modified files (last 1-2 hours)
2. Active project directories
3. Memory files and documentation
4. Configuration and settings files

### 3. Memory File Updates

#### Daily Memory File (`memory/YYYY-MM-DD.md`)
```markdown
## HH:MM - Session Transfer (Context Guardian)

**Transfer triggered:** Context usage at XX%
**Reason:** [Automatic/Manual - details]

### Active Work at Transfer:
- **Current project:** [Project name/description]
- **Last action:** [What was just completed]
- **Next steps:** [What should happen next]
- **Critical context:** [Important details to remember]

### Files Modified Recently:
- `path/to/file1.py` - [Brief description of changes]
- `path/to/file2.md` - [Brief description of changes]

### Conversation Context:
[Key points from recent user interactions]

### Transfer Notes:
[Any special instructions for new session]
```

#### Long-term Memory (`MEMORY.md`) - Main Session Only
Update with significant insights or decisions that warrant long-term preservation.

## Transfer Execution

### 1. Session Spawning
```python
# Spawn new session with preserved context
new_session = sessions_spawn(
    task=transfer_summary,
    label="context-transfer-continuation",
    cleanup="keep",  # Preserve for debugging
    timeoutSeconds=300
)
```

### 2. Handoff Message Template
```markdown
# 🔄 Session Transfer Complete

Your previous session reached context limits and was automatically transferred.

## Immediate Context:
- **Transfer time:** [timestamp]
- **Previous context:** XX% usage ([used]/[total] tokens)
- **Work preserved:** [number] files, [key project info]

## To Continue:
1. **Read today's memory:** `memory/YYYY-MM-DD.md` (latest entry)
2. **Review recent changes:** Check files listed in memory
3. **Continue conversation:** Pick up from where we left off

## Context Guardian Status:
✅ All work state preserved
✅ Memory files updated  
✅ Session monitoring active in new session

**Ready to continue where we left off!**
```

### 3. Context Validation
After transfer, verify:
- Memory files contain recent work
- Critical information preserved
- User can continue seamlessly
- New session has clean context slate

## Post-Transfer Procedures

### 1. New Session Initialization
```python
# Read preserved memory
memory_files = read_recent_memory_files(days=1)
work_context = extract_work_context(memory_files)

# Set up monitoring in new session
guardian = ContextGuardian()
guardian.start_monitoring()
```

### 2. User Communication
- Clear notification about transfer
- Summary of preserved information
- Instructions for continuation
- Confirmation that work continues

### 3. Monitoring Restart
Immediately begin context monitoring in new session to prevent future overflows.

## Error Handling

### Transfer Failures
**If session spawning fails:**
1. Alert user immediately
2. Save additional backup to memory files
3. Provide manual instructions for session reset
4. Continue in current session with reduced operations

**If memory save fails:**
1. Attempt alternative save methods
2. Create emergency context summary
3. Alert user with manual preservation instructions
4. Log error for debugging

### Recovery Procedures
**Lost context detection:**
1. Scan for incomplete transfer markers
2. Check memory file timestamps
3. Reconstruct context from available data
4. Alert user to potential gaps

**Manual recovery mode:**
```markdown
# Manual Context Recovery

If automatic transfer failed:

1. **Read memory files:** Check `memory/` folder for latest entries
2. **Scan workspace:** Look for recently modified files
3. **Review conversation:** Check for context clues in last messages  
4. **Ask user:** Confirm current project status and next steps
```

## Configuration

### Threshold Settings
```python
# Default thresholds (adjustable)
WARNING_THRESHOLD = 75    # Start saving precautionary state
TRANSFER_THRESHOLD = 85   # Initiate automatic transfer
CRITICAL_THRESHOLD = 95   # Emergency transfer (if auto failed)
```

### Memory Management
```python
# File retention policy
DAILY_MEMORY_RETENTION = 30    # days
TRANSFER_LOG_RETENTION = 7     # days
EMERGENCY_BACKUP_RETENTION = 3 # days
```

### Monitoring Frequency
```python
# Check intervals
HEARTBEAT_INTERVAL = 10    # Check every 10th heartbeat
ACTIVE_WORK_INTERVAL = 5   # Check every 5 minutes during active work
IDLE_INTERVAL = 30         # Check every 30 minutes when idle
```

## Best Practices

### Memory Efficiency
- Use progressive disclosure in memory files
- Summarize rather than dump full context
- Focus on actionable information
- Regular memory file maintenance

### User Experience
- Minimize transfer disruption
- Provide clear status updates
- Maintain conversation flow
- Preserve user preferences

### System Reliability
- Multiple backup mechanisms
- Graceful failure handling
- Recovery procedures tested
- Monitoring system health

### Integration Points
- Heartbeat system integration
- Cron job coordination
- Session management hooks
- User notification channels

This protocol ensures seamless session transitions while preserving all critical work context and maintaining optimal user experience.