# Context Monitoring Thresholds

Configuration and guidelines for context usage monitoring and transfer triggers.

## Threshold Levels

### Safe Zone (0-74%)
**Status:** Normal operation  
**Actions:** None required  
**Monitoring:** Standard heartbeat checks  

**Characteristics:**
- Ample context space available
- No risk of overflow
- Full functionality enabled
- Standard tool usage patterns

### Warning Zone (75-84%)
**Status:** Caution advised  
**Actions:** 
- Save precautionary state to memory files
- Alert user of approaching limits
- Begin preparing for potential transfer
- Reduce verbose operations

**Monitoring:** Increased frequency (every 3rd heartbeat)

**User Communication:**
```
⚠️ Context usage at XX% - approaching transfer threshold. 
Current work state saved as precaution. Consider wrapping up current task or transferring to fresh session.
```

**Automatic Actions:**
- Save current work state to daily memory
- Create checkpoint in memory files
- Log warning in transfer history
- Reduce context-heavy operations

### Critical Zone (85-94%)
**Status:** Transfer recommended  
**Actions:**
- Immediate automatic transfer sequence
- Complete memory preservation
- User notification with transfer summary
- New session spawning

**Monitoring:** Continuous (every action)

**User Communication:**
```
🚨 Context at XX% - initiating automatic session transfer to preserve work continuity.
All current work and memory will be preserved in the new session.
```

**Transfer Sequence:**
1. Capture complete work state
2. Save comprehensive memory snapshot
3. Create transfer summary
4. Spawn new session with handoff
5. Notify user of successful transfer

### Emergency Zone (95-100%)
**Status:** Immediate action required  
**Actions:**
- Emergency transfer override
- Minimal operation mode
- Force session reset if needed
- Alert user to manual intervention

**Monitoring:** Every operation

**Characteristics:**
- High risk of context overflow
- Operations may fail
- Emergency procedures only
- Manual intervention may be needed

## Configuration Parameters

### Default Thresholds
```python
SAFE_MAX = 74           # Maximum safe usage percentage
WARNING_START = 75      # Begin warning procedures  
WARNING_MAX = 84        # Maximum warning zone
CRITICAL_START = 85     # Begin transfer procedures
CRITICAL_MAX = 94       # Maximum before emergency
EMERGENCY_START = 95    # Emergency procedures
```

### Monitoring Intervals

#### Context Check Frequency
```python
# Based on current usage level
SAFE_ZONE_INTERVAL = 600     # 10 minutes
WARNING_ZONE_INTERVAL = 180  # 3 minutes  
CRITICAL_ZONE_INTERVAL = 30  # 30 seconds
EMERGENCY_ZONE_INTERVAL = 10 # 10 seconds
```

#### Heartbeat Integration
```python
# Heartbeat-based checking
SAFE_ZONE_HEARTBEATS = 10    # Every 10th heartbeat
WARNING_ZONE_HEARTBEATS = 3  # Every 3rd heartbeat  
CRITICAL_ZONE_HEARTBEATS = 1 # Every heartbeat
```

### Memory Save Triggers

#### Precautionary Saves (Warning Zone)
- Every 5% increase in usage
- Before complex operations
- On user request
- At hourly intervals

#### Complete Saves (Critical Zone)
- Immediate full state capture
- All recent file changes
- Complete conversation context
- Project status and decisions

## Threshold Customization

### User-Adjustable Settings
```python
# Allow users to customize thresholds
user_config = {
    "warning_threshold": 75,      # Default 75%
    "transfer_threshold": 85,     # Default 85%  
    "emergency_threshold": 95,    # Default 95%
    "aggressive_mode": False      # Earlier transfers if True
}
```

### Aggressive Mode
When enabled:
- Warning starts at 65%
- Transfer starts at 75%
- More frequent memory saves
- Proactive session management

### Conservative Mode  
When enabled:
- Warning starts at 80%
- Transfer starts at 90%
- Larger memory buffers
- User confirmation required

## Context Size Estimation

### Token Calculation
```python
# Rough estimates for common operations
CONTEXT_ESTIMATES = {
    "heartbeat": 50,           # tokens
    "simple_command": 100,     # tokens  
    "file_read": 200,          # tokens + file size
    "web_search": 300,         # tokens
    "code_generation": 500,    # tokens
    "complex_analysis": 1000   # tokens
}
```

### Safety Margins
- Reserve 5% for system overhead
- Reserve 10% for unexpected operations
- Reserve 15% for error handling

## Optimization Strategies

### Context Reduction Techniques

#### At Warning Level (75%):
- Summarize long outputs instead of full content
- Skip verbose confirmations
- Use shortened status updates
- Defer non-critical operations

#### At Critical Level (85%):
- Minimal output mode
- Essential operations only
- Prepare transfer immediately
- Block context-heavy operations

### Memory Management
```python
# Efficient memory usage patterns
def efficient_memory_save():
    """Save only essential information."""
    return {
        "timestamp": now(),
        "active_project": get_current_project(),
        "last_action": get_last_user_action(),
        "next_steps": get_planned_actions(),
        "critical_files": get_recent_files(hours=1)
    }
```

## Monitoring Integration

### Heartbeat System
```markdown
# Add to HEARTBEAT.md
## Context Monitoring (Every 4th heartbeat)
- Check session context usage
- Apply threshold-based actions
- Save memory if needed
- Alert on warning/critical levels
```

### Cron Jobs
```json
{
  "schedule": {"kind": "every", "everyMs": 300000},
  "payload": {
    "kind": "systemEvent", 
    "text": "Context Guardian: Monitor session limits and transfer if critical"
  },
  "sessionTarget": "main"
}
```

### Manual Triggers
- `Check my context status`
- `What's my current context usage?`
- `Transfer session if needed`
- `Force context monitoring check`

## Troubleshooting

### Common Issues

#### False Positives
**Problem:** Transfer triggered unnecessarily  
**Solution:** Adjust thresholds, check context calculation accuracy

#### Missed Transfers  
**Problem:** Context overflow not detected  
**Solution:** Lower thresholds, increase monitoring frequency

#### Memory Loss
**Problem:** Context lost during transfer  
**Solution:** Verify memory save procedures, check file permissions

#### Performance Impact
**Problem:** Monitoring slows operations  
**Solution:** Optimize check frequency, use background monitoring

### Debugging Tools
```python
# Context usage debugging
def debug_context_usage():
    status = get_session_status()
    print(f"Context: {status['contextUsage']}")
    print(f"Tokens: {status['tokenUsage']}")
    print(f"Threshold status: {assess_risk_level()}")
```

This threshold system provides intelligent, configurable context management that adapts to usage patterns and user preferences while ensuring work continuity.