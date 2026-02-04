#!/usr/bin/env python3
"""Test Context Guardian v2 with real session data."""

import json
import sys
import os

# Import the v2 functions
sys.path.append('/Users/openclaw1/.openclaw/workspace')

def parse_sessions_list(sessions_data):
    """Parse sessions list JSON to extract context usage for all sessions."""
    if not sessions_data.get('sessions'):
        return []
    
    session_contexts = []
    for session in sessions_data['sessions']:
        session_key = session.get('key', 'unknown')
        total_tokens = session.get('totalTokens', 0)
        context_tokens = session.get('contextTokens', 200000)  # Default to 200k
        
        percentage = (total_tokens / context_tokens) * 100 if context_tokens > 0 else 0
        
        session_contexts.append({
            'key': session_key,
            'tokens_used': total_tokens,
            'context_limit': context_tokens,
            'percentage': percentage,
            'channel': session.get('channel', 'unknown'),
            'last_updated': session.get('updatedAt', 0)
        })
    
    return session_contexts

def check_all_sessions_context(sessions_data):
    """Check context usage across all sessions and identify issues."""
    session_contexts = parse_sessions_list(sessions_data)
    
    alerts = []
    critical_sessions = []
    warning_sessions = []
    
    for session in session_contexts:
        percentage = session['percentage']
        key = session['key']
        
        if percentage >= 85:  # Critical threshold
            critical_sessions.append(session)
            alerts.append(f"🚨 CRITICAL: Session {key} at {percentage:.1f}% context usage")
        elif percentage >= 75:  # Warning threshold  
            warning_sessions.append(session)
            alerts.append(f"⚠️  WARNING: Session {key} at {percentage:.1f}% context usage")
    
    return {
        'alerts': alerts,
        'critical_sessions': critical_sessions,
        'warning_sessions': warning_sessions,
        'all_sessions': session_contexts,
        'needs_action': len(critical_sessions) > 0 or len(warning_sessions) > 0
    }

def generate_context_report(check_result):
    """Generate a formatted report for the monitoring results."""
    if not check_result['needs_action']:
        return "HEARTBEAT_OK"
    
    report = []
    
    if check_result['critical_sessions']:
        report.append("🚨 **CRITICAL CONTEXT ALERTS:**")
        for session in check_result['critical_sessions']:
            report.append(f"- {session['key']}: {session['percentage']:.1f}% usage")
            report.append(f"  → Immediate action needed: Use `/new` or `/reset` in this session")
    
    if check_result['warning_sessions']:
        report.append("⚠️  **Context Warning Sessions:**")
        for session in check_result['warning_sessions']:
            report.append(f"- {session['key']}: {session['percentage']:.1f}% usage")
            report.append(f"  → Prepare for session reset soon")
    
    return "\n".join(report)

def save_monitoring_state(session_contexts):
    """Save current monitoring state to file.""" 
    from datetime import datetime
    timestamp = datetime.now().isoformat()
    
    state = {
        'timestamp': timestamp,
        'sessions_monitored': len(session_contexts),
        'sessions': session_contexts
    }
    
    os.makedirs('memory', exist_ok=True)
    
    with open('memory/context-guardian-state.json', 'w') as f:
        json.dump(state, f, indent=2)

def test_with_real_data():
    """Test with the current sessions data."""
    
    # Real sessions data from sessions_list 
    sessions_data = {
        "count": 3,
        "sessions": [
            {
                "key": "agent:main:main",
                "kind": "other", 
                "channel": "telegram",
                "displayName": "Jo Ma (@DJSoma) id:427062610",
                "model": "claude-sonnet-4-20250514",
                "contextTokens": 200000,
                "totalTokens": 53190,
                "updatedAt": 1770215013700
            },
            {
                "key": "agent:main:cron:8463c218-ea6a-43c6-aec6-8436f90c24a2",
                "kind": "other",
                "channel": "unknown", 
                "model": "claude-sonnet-4-20250514",
                "contextTokens": 200000,
                "totalTokens": 28196,
                "updatedAt": 1770206400019
            },
            {
                "key": "agent:main:cron:91cbde8b-0c5b-4e9a-bfc8-8523d70ec90e",
                "kind": "other",
                "channel": "unknown",
                "model": "claude-sonnet-4-20250514", 
                "contextTokens": 200000,
                "totalTokens": 36788,
                "updatedAt": 1770188400020
            }
        ]
    }
    
    print("🛡️ Context Guardian v2.0 - Testing with Real Data")
    print("=" * 60)
    
    # Run the context check
    check_result = check_all_sessions_context(sessions_data)
    
    print("📊 Session Analysis:")
    for session in check_result['all_sessions']:
        status_icon = "🟢"
        if session['percentage'] >= 85:
            status_icon = "🔴" 
        elif session['percentage'] >= 75:
            status_icon = "🟡"
        elif session['percentage'] >= 50:
            status_icon = "🟠"
            
        print(f"{status_icon} {session['key']}")
        print(f"   └── {session['percentage']:.1f}% usage ({session['tokens_used']:,}/{session['context_limit']:,} tokens)")
        print(f"   └── Channel: {session['channel']}")
    
    print(f"\n🎯 Result: {'Action needed!' if check_result['needs_action'] else 'All sessions safe'}")
    
    if check_result['needs_action']:
        print("\n📢 Generated Alert:")
        print(generate_context_report(check_result))
    else:
        print("\n✅ Would return: HEARTBEAT_OK")
    
    # Save monitoring state
    save_monitoring_state(check_result['all_sessions'])
    print("\n💾 Monitoring state saved to memory/context-guardian-state.json")

if __name__ == "__main__":
    test_with_real_data()