#!/usr/bin/env python3
"""
Context Guardian v2.0 - Multi-Session Monitor for OpenClaw

Enhanced to monitor ALL active sessions for context overflow.
Prevents the silent failures that happen in background/cron sessions.
"""

import re
import json
from datetime import datetime
import os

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

def save_monitoring_state(session_contexts):
    """Save current monitoring state to file for persistence."""
    timestamp = datetime.now().isoformat()
    
    state = {
        'timestamp': timestamp,
        'sessions_monitored': len(session_contexts),
        'sessions': session_contexts
    }
    
    os.makedirs('memory', exist_ok=True)
    
    with open('memory/context-guardian-state.json', 'w') as f:
        json.dump(state, f, indent=2)
    
    # Also log to daily memory
    today = datetime.now().strftime('%Y-%m-%d')
    log_entry = f"\n## {datetime.now().strftime('%H:%M')} - Context Guardian Check\n"
    
    for session in session_contexts:
        if session['percentage'] > 50:  # Only log sessions with significant usage
            log_entry += f"- **{session['key']}**: {session['percentage']:.1f}% ({session['tokens_used']:,}/{session['context_limit']:,} tokens)\n"
    
    with open(f'memory/{today}.md', 'a') as f:
        f.write(log_entry)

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

def main():
    """Main monitoring function - called from heartbeat."""
    print("Context Guardian v2.0 - Multi-Session Monitor")
    print("=" * 50)
    
    # This would be called with sessions_list output from heartbeat
    # For testing, return monitoring status
    return {
        "status": "monitoring_all_sessions",
        "version": "2.0", 
        "cross_session_monitoring": True,
        "thresholds": {
            "warning": 75,
            "critical": 85
        }
    }

if __name__ == "__main__":
    result = main()
    print(json.dumps(result, indent=2))