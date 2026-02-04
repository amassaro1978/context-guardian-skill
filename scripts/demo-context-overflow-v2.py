#!/usr/bin/env python3
"""Demonstrate Context Guardian v2 catching overflow scenarios."""

import json
import sys
import os
from datetime import datetime

# Copy the functions for demo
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

def demo_overflow_scenario():
    """Simulate what would happen if cron session approached overflow."""
    
    print("🎭 Context Guardian v2.0 - Overflow Demo")
    print("=" * 50)
    print("Simulating what v2 would have caught when you got overflow errors...")
    print()
    
    # Simulate the scenario from this morning when cron sessions were approaching limits
    overflow_sessions_data = {
        "count": 3,
        "sessions": [
            {
                "key": "agent:main:main", 
                "channel": "telegram",
                "contextTokens": 200000,
                "totalTokens": 45000,  # Main session was fine
                "updatedAt": 1770215013700
            },
            {
                "key": "agent:main:cron:morning-briefing",
                "channel": "unknown",
                "contextTokens": 200000, 
                "totalTokens": 160000,  # 80% - would trigger warning!
                "updatedAt": 1770206400019
            },
            {
                "key": "agent:main:cron:nightly-research", 
                "channel": "unknown",
                "contextTokens": 200000,
                "totalTokens": 175000,  # 87.5% - would trigger critical!
                "updatedAt": 1770188400020
            }
        ]
    }
    
    print("📊 Simulated Session States (what caused your overflow):")
    check_result = check_all_sessions_context(overflow_sessions_data)
    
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
    
    print(f"\n🎯 Context Guardian v2 Detection: {'ALERTS TRIGGERED!' if check_result['needs_action'] else 'All safe'}")
    
    if check_result['needs_action']:
        print("\n📢 v2 Would Have Alerted You With:")
        print("=" * 40)
        report = generate_context_report(check_result)
        print(report)
        
        print("\n💡 **This would have PREVENTED your overflow errors!**")
        print("Instead of silent failures, you'd get proactive alerts.")
    
    print(f"\n🔄 **Comparison:**")
    print(f"❌ **Old system:** Only monitored current session → missed cron session overflow")
    print(f"✅ **v2 system:** Monitors ALL sessions → catches problems early")

if __name__ == "__main__":
    demo_overflow_scenario()