#!/usr/bin/env python3
"""
Test Context Guardian transfer at critical threshold
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

from scripts.context_monitor import ContextGuardian

def test_critical_transfer():
    """Test Context Guardian with critical context usage."""
    
    # Simulate critical session data (87% usage)
    critical_status = {
        'contextUsage': {
            'used': 174000,
            'total': 200000, 
            'percentage': 87
        },
        'tokenUsage': {
            'input': 1500,
            'output': 3500
        }
    }
    
    print("🚨 Testing Context Guardian at CRITICAL threshold...")
    print(f"📊 Simulated data: {critical_status['contextUsage']['percentage']}% context usage")
    
    # Initialize guardian
    guardian = ContextGuardian()
    
    # Test risk assessment
    risk_level, percentage = guardian.assess_context_risk(critical_status)
    print(f"🎯 Risk assessment: {risk_level.upper()} at {percentage}%")
    
    if risk_level == "critical":
        print("🔄 Testing full transfer sequence...")
        
        # Capture work state
        work_state = guardian.capture_work_state()
        print(f"📄 Work state captured: {len(work_state['workspace_files'])} files")
        
        # Execute transfer
        success = guardian.execute_transfer(work_state, critical_status)
        print(f"🚀 Transfer executed: {'SUCCESS' if success else 'FAILED'}")
        
        return success
    
    return False

if __name__ == "__main__":
    test_critical_transfer()