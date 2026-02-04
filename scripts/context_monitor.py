#!/usr/bin/env python3
"""
Context Guardian - Session Context Monitor and Transfer System

Monitors OpenClaw session context usage and automatically handles
session transfers when approaching limits to preserve work continuity.
"""

import json
import sys
import argparse
import subprocess
import os
from datetime import datetime
from typing import Dict, Any, Optional, Tuple


class ContextGuardian:
    def __init__(self):
        self.warning_threshold = 75  # Percentage
        self.transfer_threshold = 85  # Percentage
        self.workspace = os.getcwd()
        self.memory_dir = os.path.join(self.workspace, "memory")
        
    def get_session_status(self) -> Optional[Dict[str, Any]]:
        """Get current session status including context usage."""
        try:
            # In actual OpenClaw, we'd use the session_status tool directly
            # For testing, simulate with openclaw status command
            result = subprocess.run(['openclaw', 'status'], 
                                   capture_output=True, text=True, timeout=30)
            if result.returncode != 0:
                print(f"Error getting session status: {result.stderr}")
                return None
            
            # Parse the session status output
            lines = result.stdout.strip().split('\n')
            status = {}
            
            for line in lines:
                if 'Context:' in line and '%' in line:
                    # Extract context usage like "📚 Context: 78k/200k (39%)"
                    parts = line.split()
                    for i, part in enumerate(parts):
                        if part.endswith('%'):
                            percentage_str = part.rstrip('%)(%')
                            try:
                                percentage = int(percentage_str)
                                # Find the fraction part like "78k/200k"
                                for j in range(max(0, i-3), min(len(parts), i+3)):
                                    if '/' in parts[j]:
                                        used_str, total_str = parts[j].split('/')
                                        status['contextUsage'] = {
                                            'used': self._parse_size(used_str),
                                            'total': self._parse_size(total_str),
                                            'percentage': percentage
                                        }
                                        break
                                break
                            except ValueError:
                                continue
                elif 'Tokens:' in line:
                    # Extract token usage like "🧮 Tokens: 11 in / 134 out"
                    parts = line.split()
                    try:
                        for i, part in enumerate(parts):
                            if part == 'in' and i > 0:
                                input_tokens = int(parts[i-1])
                                if i+2 < len(parts) and parts[i+1] == '/':
                                    output_tokens = int(parts[i+2])
                                    status['tokenUsage'] = {
                                        'input': input_tokens,
                                        'output': output_tokens
                                    }
                                break
                    except (ValueError, IndexError):
                        continue
            
            return status if status else None
            
        except subprocess.TimeoutExpired:
            print("Timeout getting session status")
            return None
        except Exception as e:
            print(f"Error getting session status: {e}")
            return None
    
    def _parse_size(self, size_str: str) -> int:
        """Parse size string like '78k' or '200k' to integer."""
        size_str = size_str.lower().strip()
        if size_str.endswith('k'):
            return int(size_str[:-1]) * 1000
        elif size_str.endswith('m'):
            return int(size_str[:-1]) * 1000000
        else:
            return int(size_str)
    
    def assess_context_risk(self, status: Dict[str, Any]) -> Tuple[str, int]:
        """Assess context usage risk level."""
        if 'contextUsage' not in status:
            return "unknown", 0
            
        percentage = status['contextUsage']['percentage']
        
        if percentage >= self.transfer_threshold:
            return "critical", percentage
        elif percentage >= self.warning_threshold:
            return "warning", percentage
        else:
            return "safe", percentage
    
    def capture_work_state(self) -> Dict[str, Any]:
        """Capture current work state for transfer."""
        state = {
            "timestamp": datetime.now().isoformat(),
            "transfer_reason": "context_limit_approaching",
            "workspace_files": [],
            "active_projects": [],
            "critical_context": ""
        }
        
        # Scan workspace for recent files
        try:
            for root, dirs, files in os.walk(self.workspace):
                for file in files:
                    if file.endswith(('.md', '.py', '.json', '.txt')):
                        filepath = os.path.join(root, file)
                        rel_path = os.path.relpath(filepath, self.workspace)
                        mod_time = os.path.getmtime(filepath)
                        
                        # Include files modified in last hour
                        if datetime.now().timestamp() - mod_time < 3600:
                            state["workspace_files"].append({
                                "path": rel_path,
                                "modified": datetime.fromtimestamp(mod_time).isoformat()
                            })
        except Exception as e:
            print(f"Warning: Could not scan workspace files: {e}")
        
        return state
    
    def save_transfer_memory(self, work_state: Dict[str, Any], context_info: Dict[str, Any]):
        """Save current state to memory files before transfer."""
        today = datetime.now().strftime("%Y-%m-%d")
        memory_file = os.path.join(self.memory_dir, f"{today}.md")
        
        # Ensure memory directory exists
        os.makedirs(self.memory_dir, exist_ok=True)
        
        # Create or append to today's memory file
        transfer_entry = f"""
## {datetime.now().strftime('%H:%M')} - Session Transfer (Context Guardian)

**Transfer triggered:** Context usage at {context_info['contextUsage']['percentage']}% 
**Reason:** Approaching {self.transfer_threshold}% transfer threshold

### Work State at Transfer:
- **Active files:** {len(work_state['workspace_files'])} recently modified
- **Context used:** {context_info['contextUsage']['used']:,}/{context_info['contextUsage']['total']:,} tokens
- **Session tokens:** {context_info.get('tokenUsage', {}).get('input', 0)} in / {context_info.get('tokenUsage', {}).get('output', 0)} out

### Files to Review in New Session:
"""
        
        for file_info in work_state['workspace_files']:
            transfer_entry += f"- `{file_info['path']}` (modified {file_info['modified']})\n"
        
        transfer_entry += f"""
### Transfer Notes:
- Session transferred automatically by Context Guardian
- New session should review recent memory files
- Continue work from current state
- All memory files preserved

---
"""
        
        # Append to memory file
        try:
            with open(memory_file, 'a', encoding='utf-8') as f:
                f.write(transfer_entry)
            print(f"✅ Saved transfer state to {memory_file}")
        except Exception as e:
            print(f"❌ Error saving transfer memory: {e}")
    
    def create_transfer_summary(self, work_state: Dict[str, Any]) -> str:
        """Create summary for new session handoff."""
        summary = f"""# Session Transfer Summary - {datetime.now().strftime('%Y-%m-%d %H:%M')}

This session was automatically transferred by Context Guardian due to approaching context limits.

## Current Work Context:
- **Transfer time:** {datetime.now().strftime('%H:%M %Z')}
- **Active files:** {len(work_state['workspace_files'])} recently modified
- **Workspace:** {self.workspace}

## Immediate Actions for New Session:
1. Read today's memory file: `memory/{datetime.now().strftime('%Y-%m-%d')}.md`
2. Check recent workspace files for context
3. Continue previous conversation thread
4. Monitor context usage proactively

## Recent Files to Review:
"""
        
        for file_info in work_state['workspace_files'][:5]:  # Top 5 most recent
            summary += f"- `{file_info['path']}`\n"
        
        if len(work_state['workspace_files']) > 5:
            summary += f"- ... and {len(work_state['workspace_files']) - 5} more files\n"
        
        summary += """
**Context Guardian** will continue monitoring the new session.
Work continuity preserved through memory files."""
        
        return summary
    
    def execute_transfer(self, work_state: Dict[str, Any], context_info: Dict[str, Any]) -> bool:
        """Execute the session transfer process."""
        print("🔄 Executing session transfer...")
        
        # 1. Save current state
        self.save_transfer_memory(work_state, context_info)
        
        # 2. Create transfer summary
        transfer_summary = self.create_transfer_summary(work_state)
        
        # 3. In actual OpenClaw, this would use sessions_spawn
        print("📝 Transfer summary created")
        print("🚀 Ready to spawn new session")
        
        # For demo purposes, just print the transfer summary
        print("\n" + "="*60)
        print("TRANSFER SUMMARY FOR NEW SESSION:")
        print("="*60)
        print(transfer_summary)
        print("="*60)
        
        return True
    
    def monitor_and_act(self) -> bool:
        """Main monitoring function - check context and act if needed."""
        print("🔍 Checking session context usage...")
        
        # Get current session status
        status = self.get_session_status()
        if not status:
            print("❌ Could not get session status")
            return False
        
        # Assess risk level
        risk_level, percentage = self.assess_context_risk(status)
        
        print(f"📊 Context usage: {percentage}% ({risk_level})")
        
        if risk_level == "safe":
            print("✅ Context usage within safe limits")
            return True
            
        elif risk_level == "warning":
            print(f"⚠️  Warning: Context at {percentage}% - approaching transfer threshold")
            # Save current state as precaution
            work_state = self.capture_work_state()
            self.save_transfer_memory(work_state, status)
            print("💾 Current work state saved as precaution")
            return True
            
        elif risk_level == "critical":
            print(f"🚨 Critical: Context at {percentage}% - initiating transfer")
            work_state = self.capture_work_state()
            return self.execute_transfer(work_state, status)
        
        return False


def main():
    parser = argparse.ArgumentParser(description='Context Guardian - Monitor and manage session context')
    parser.add_argument('--check', action='store_true', help='Check current context status')
    parser.add_argument('--transfer-if-needed', action='store_true', help='Transfer if approaching limits')
    parser.add_argument('--force-transfer', action='store_true', help='Force immediate transfer')
    parser.add_argument('--warning-threshold', type=int, default=75, help='Warning threshold percentage')
    parser.add_argument('--transfer-threshold', type=int, default=85, help='Transfer threshold percentage')
    
    args = parser.parse_args()
    
    # Initialize guardian
    guardian = ContextGuardian()
    guardian.warning_threshold = args.warning_threshold
    guardian.transfer_threshold = args.transfer_threshold
    
    if args.force_transfer:
        print("🚨 Force transfer requested")
        work_state = guardian.capture_work_state()
        # Mock context info for forced transfer
        mock_context = {
            'contextUsage': {'percentage': 100, 'used': 200000, 'total': 200000},
            'tokenUsage': {'input': 1000, 'output': 5000}
        }
        success = guardian.execute_transfer(work_state, mock_context)
        sys.exit(0 if success else 1)
    
    if args.check or args.transfer_if_needed:
        success = guardian.monitor_and_act()
        sys.exit(0 if success else 1)
    
    # Default: just check status
    status = guardian.get_session_status()
    if status:
        risk_level, percentage = guardian.assess_context_risk(status)
        print(f"Context: {percentage}% ({risk_level})")
    else:
        print("Could not retrieve session status")
        sys.exit(1)


if __name__ == "__main__":
    main()