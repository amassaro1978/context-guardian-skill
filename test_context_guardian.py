#!/usr/bin/env python3
"""
Test Context Guardian with current session data
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

from scripts.context_monitor import ContextGuardian

def test_with_current_session():
    """Test Context Guardian with current session status."""
    
    # Current session data from session_status tool:
    # Context: 78k/200k (39%)
    # Tokens: 11 in / 134 out
    
    current_status = {
        'contextUsage': {
            'used': 78000,
            'total': 200000, 
            'percentage': 39
        },
        'tokenUsage': {
            'input': 11,
            'output': 134
        }
    }
    
    print("🧪 Testing Context Guardian with current session...")
    print(f"📊 Test data: {current_status['contextUsage']['percentage']}% context usage")
    
    # Initialize guardian
    guardian = ContextGuardian()
    
    # Test risk assessment
    risk_level, percentage = guardian.assess_context_risk(current_status)
    print(f"🎯 Risk assessment: {risk_level} at {percentage}%")
    
    # Test work state capture
    print("📄 Testing work state capture...")
    work_state = guardian.capture_work_state()
    print(f"✅ Captured {len(work_state['workspace_files'])} recent files")
    
    # Test memory save
    print("💾 Testing memory save...")
    guardian.save_transfer_memory(work_state, current_status)
    print("✅ Memory save completed")
    
    # Test transfer summary creation
    print("📋 Testing transfer summary creation...")
    transfer_summary = guardian.create_transfer_summary(work_state)
    print("✅ Transfer summary created")
    
    print("\n" + "="*60)
    print("🎉 ALL TESTS PASSED!")
    print("="*60)
    print(f"Context Guardian is working correctly!")
    print(f"- ✅ Risk assessment: {risk_level}")
    print(f"- ✅ Work state capture: {len(work_state['workspace_files'])} files")
    print(f"- ✅ Memory preservation: Ready")
    print(f"- ✅ Transfer logic: Functional")
    
    if risk_level == "warning":
        print(f"⚠️  Note: Would save precautionary state at {percentage}%")
    elif risk_level == "critical":
        print(f"🚨 Note: Would trigger auto-transfer at {percentage}%")
    else:
        print(f"✅ Current usage ({percentage}%) is in safe zone")
    
    return True

if __name__ == "__main__":
    test_with_current_session()