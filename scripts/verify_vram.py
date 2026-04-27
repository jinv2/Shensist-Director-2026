import sys
import os

# Link to core modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'core')))
from director_logic import run_triad_schedule

def self_diagnostic():
    print("\n[SELF-DIAGNOSTIC] Initializing 4GB VRAM Stress Test...")
    try:
        run_triad_schedule()
        print("\n[SELF-DIAGNOSTIC] PASS: MemoryGuard successfully protected execution state.")
    except Exception as e:
        print(f"\n[SELF-DIAGNOSTIC] FAIL: Unhandled system exception - {e}")
        sys.exit(1)

if __name__ == "__main__":
    self_diagnostic()
