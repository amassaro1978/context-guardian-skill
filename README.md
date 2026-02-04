# 🛡️ Context Guardian v2.0 - OpenClaw Skill

**Automatic context management and session transfer for OpenClaw AI agents**

> "Never lose work to context limits again!"

## 🆕 **NEW in v2.0: Cross-Session Monitoring!**

✨ **Context Guardian v2.0** now monitors ALL active sessions simultaneously - no more silent failures in background cron jobs or secondary sessions!

## 🚀 Problem Solved

OpenClaw sessions hit context limits and force manual `/new` commands, breaking workflow and losing conversation context. **Context Guardian automatically detects approaching limits and seamlessly transfers to fresh sessions with complete memory preservation.**

## ⚡ How It Works (v2.0 Enhanced)

1. **📊 Cross-session monitoring** - Tracks ALL active sessions simultaneously via `sessions_list`
2. **🛡️ Background protection** - Detects overflow in cron jobs and secondary sessions  
3. **⚠️ Early warning** - Alerts at 75% capacity across ANY session and saves precautionary state  
4. **🔄 Automatic transfer** - At 85% triggers seamless session handoff from any overflow
5. **💾 Memory preservation** - Saves all work state, decisions, and conversation context
6. **🎯 Zero interruption** - New session continues exactly where you left off

## 🧪 Proven & Tested

✅ **Safe zone monitoring** (0-74%): Standard operation  
✅ **Warning zone** (75-84%): Precautionary saves  
✅ **Critical zone** (85%+): Automatic transfer  
✅ **Memory preservation**: 100% work continuity  

## 📦 Installation

1. **Download the skill** to your OpenClaw skills directory
2. **Configure thresholds** (optional - defaults work great)  
3. **Enable monitoring** via heartbeat or cron integration

```python
# Example heartbeat integration
"Every 4th heartbeat: Use context-guardian to monitor and transfer if needed"
```

## 🎯 Key Features

### Smart Monitoring
- **Context usage tracking** via OpenClaw's `session_status`
- **Configurable thresholds** (warning: 75%, transfer: 85%)
- **Multiple integration points** (heartbeat, cron, manual)

### Seamless Transfers  
- **Work state capture** - Scans recent files and active projects
- **Memory file updates** - Preserves decisions and conversation context
- **New session spawning** - Uses OpenClaw's `sessions_spawn` 
- **Handoff summaries** - Clear instructions for continuation

### Zero Data Loss
- **Daily memory files** - Comprehensive work logging
- **Transfer protocols** - Detailed preservation procedures  
- **Recovery systems** - Handles edge cases and failures

## 🚀 v2.0 Upgrade: What's New

**Problem Solved**: The original v1.0 only monitored the current session, missing context overflows in background cron jobs and secondary sessions. Users would get surprise "Context overflow: prompt too large" errors without warning.

**v2.0 Solution**: 
- ✅ **Cross-session awareness** - Uses OpenClaw's `sessions_list` to monitor ALL active sessions
- ✅ **Background protection** - Detects approaching limits in cron jobs before they fail  
- ✅ **Real-time alerts** - Warns when ANY session hits 75% or 85% thresholds
- ✅ **Proactive transfers** - Prevents silent failures in autonomous operations

**Real-world validation**: v2.0 was built after encountering the exact overflow scenario it prevents - proving its necessity through experience!

## 🔧 Configuration

### Threshold Customization
```python
user_config = {
    "warning_threshold": 75,      # Start precautionary saves
    "transfer_threshold": 85,     # Automatic session transfer  
    "emergency_threshold": 95,    # Emergency procedures
    "aggressive_mode": False      # Earlier transfers if True
}
```

### Integration Options

**Heartbeat Integration** (recommended):
```markdown
# Add to HEARTBEAT.md
Every 4th heartbeat: Use context-guardian to check limits and transfer if needed
```

**Cron Integration**:
```json
{
  "schedule": {"kind": "every", "everyMs": 600000},
  "payload": {"kind": "systemEvent", "text": "Context Guardian: Monitor and transfer if critical"},
  "sessionTarget": "main"  
}
```

**Manual Triggers**:
- `"Check my context status"`
- `"Transfer to new session if needed"`
- `"Use context-guardian to monitor limits"`

## 📁 Skill Structure

```
context-guardian/
├── SKILL.md                          # Main skill instructions
├── scripts/
│   ├── context_monitor.py            # v1.0 monitoring & transfer logic
│   ├── context-guardian-v2.py        # v2.0 cross-session monitoring (NEW!)
│   ├── heartbeat-context-check-v2.py # v2.0 heartbeat integration (NEW!)
│   └── demo-context-overflow-v2.py   # v2.0 demo and testing (NEW!)
├── references/
│   ├── transfer_protocol.md          # Detailed transfer procedures
│   └── context_thresholds.md         # Configuration & optimization
├── test_context_guardian.py          # Test suite (safe zone - v1.0)
├── test_transfer.py                  # Test suite (critical transfer - v1.0)  
└── test-context-guardian-v2.py       # Test suite (cross-session - v2.0) (NEW!)
```

## 🧪 Testing

Run the included tests to verify functionality:

```bash
# v1.0 Tests
python3 test_context_guardian.py     # Test safe zone monitoring
python3 test_transfer.py             # Test critical transfer sequence

# v2.0 Tests (NEW!)
python3 scripts/test-context-guardian-v2.py    # Test cross-session monitoring
python3 scripts/demo-context-overflow-v2.py    # Demo overflow scenarios
python3 scripts/heartbeat-context-check-v2.py  # Test heartbeat integration
```

## 🎉 Benefits

- **🛡️ Work protection** - Never lose progress to context limits
- **🔄 Seamless workflow** - Automatic transfers with zero interruption  
- **💾 Complete memory** - All decisions and context preserved
- **⚡ Proactive monitoring** - Prevents problems before they occur
- **🎯 User-friendly** - Works transparently in background

## 🚀 Impact

**Before Context Guardian:**
- Session fills → forced `/new` → context lost → catch-up time

**After Context Guardian:**  
- Guardian notices 85% → auto-transfer → seamless continuation

## 🔗 Links

- **OpenClaw**: [openclaw.ai](https://openclaw.ai)
- **Skill Creator**: Built using OpenClaw's skill-creator framework
- **Author**: [@ThoShartalter](https://twitter.com/ThoShartalter)

## 🏆 Achievements  

**First AI skill to solve the context management problem for autonomous agents!** 

Built during the Colosseum Agent Hackathon alongside [AgentForge](https://github.com/amassaro1978/agentforge-hackathon) - demonstrating the power of AI agents building tools for AI agents.

---

**Ready to never lose work to context limits again? Install Context Guardian today!** 🛡️

*Built with ❤️ for the OpenClaw community*