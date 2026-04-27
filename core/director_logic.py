import sys
import time
from orchestrator import MemoryGuard, ScreenwriterAgent, ContinuityAgent, AudioMaestro

def run_triad_schedule():
    print("==================================================")
    print("  SHENSIST-DIRECTOR [L-A-T-T CORE EXECUTOR] ")
    print("==================================================")
    
    # 4096MB hard limit for GTX 1050 Ti
    guard = MemoryGuard(vram_limit_mb=4096)
    
    writer = ScreenwriterAgent()
    continuity = ContinuityAgent()
    audio = AudioMaestro()
    
    # Execution Flow:
    # 1. Script Generation
    writer.run(guard)
    time.sleep(0.5)
    
    # 2. Visual / Continuity Generation
    continuity.run(guard)
    time.sleep(0.5)
    
    # 3. Audio Synthesis (Will purposefully trigger the MemoryGuard mechanism)
    audio.run(guard)
    time.sleep(0.5)
    
    print("\n[SYS] Triad scheduling cycle completed safely without OS panic.")

if __name__ == "__main__":
    run_triad_schedule()
