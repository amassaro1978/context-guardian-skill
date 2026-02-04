#!/usr/bin/env python3
"""
Heartbeat Context Check v2.0
Integration script for Context Guardian v2 cross-session monitoring.

This script should be called from heartbeats to check ALL sessions for context issues.
"""

import json
import sys
from datetime import datetime
import os

# Import the v2 context guardian functions
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from context_guardian_v2 import check_all_sessions_context, save_monitoring_state, generate_context_report

def run_heartbeat_context_check():
    """
    Main heartbeat integration function.
    
    Expected to be called with sessions_list output piped in,
    or with access to sessions_list tool result.
    """
    
    # For now, return instructions for manual integration
    # In practice, this would receive sessions_list JSON data
    
    instructions = {
        "integration_steps": [
            "1. Call sessions_list tool in heartbeat",
            "2. Pass JSON result to check_all_sessions_context()",
            "3. Generate alerts for any sessions over 75%",
            "4. Return alerts or HEARTBEAT_OK if all safe"
        ],
        "manual_heartbeat_code": """
# Add this to heartbeat processing:

sessions_result = sessions_list(limit=20)
from context_guardian_v2 import check_all_sessions_context, generate_context_report

context_check = check_all_sessions_context(sessions_result)
if context_check['needs_action']:
    return generate_context_report(context_check)
else:
    # Continue with other heartbeat checks...
    return 'HEARTBEAT_OK'
        """
    }
    
    return instructions

def simulate_context_check(sample_sessions_data):
    """Simulate context checking with sample data."""
    
    print("Context Guardian v2.0 - Cross-Session Monitor")
    print("=" * 50)
    
    if not sample_sessions_data:
        print("✅ No sessions data - monitoring ready")
        return "HEARTBEAT_OK"
    
    # Parse and check sessions
    check_result = check_all_sessions_context(sample_sessions_data)
    
    if check_result['needs_action']:
        print("🚨 Context issues detected!")
        for alert in check_result['alerts']:
            print(alert)
        
        report = generate_context_report(check_result)
        print(f"\nGenerated report:\n{report}")
        return report
    else:
        print("✅ All sessions within safe context limits")
        return "HEARTBEAT_OK"

if __name__ == "__main__":
    # Test the integration
    result = run_heartbeat_context_check()
    print(json.dumps(result, indent=2))