import time
import sys

class MemoryGuard:
    """
    Shensist-Director [L-A-T-T] Memory Guard
    Strict 4GB VRAM (GTX 1050 Ti) budget orchestrator.
    Auto-switches allocations to prevent OOM panics.
    """
    def __init__(self, vram_limit_mb=4096):
        self.vram_limit_mb = vram_limit_mb
        self.current_vram_usage = 0
        self.process_registry = {}
        
    def request_allocation(self, requested_vram_mb, process_name):
        print(f"[{process_name}] -> Requires {requested_vram_mb} MB VRAM.")
        
        if self.current_vram_usage + requested_vram_mb > self.vram_limit_mb:
            print(f" [!] MEMORY_GUARD ALERT: VRAM Request exceeds 4096MB limit. (Current: {self.current_vram_usage}MB)")
            self._purge_vram()
            
            # Simulated fallback if purge wasn't enough
            if self.current_vram_usage + requested_vram_mb > self.vram_limit_mb:
                 print(f" [!] MEMORY_GUARD FALLBACK: Offloading {process_name} to System RAM via CPU.")
                 return "STATUS_CPU_FALLBACK"
        
        self.current_vram_usage += requested_vram_mb
        self.process_registry[process_name] = requested_vram_mb
        return "STATUS_VRAM_ALLOCATED"

    def _purge_vram(self):
        print(" [*] MEMORY_GUARD ACTION: Purging idle tensors and context cache...")
        self.current_vram_usage = 0  # In a realistic scenario, this unloads specific subprocesses
        self.process_registry.clear()
        time.sleep(0.5)

class ScreenwriterAgent:
    def run(self, guard):
        print("\n>>> Starting Screenwriter-Agent (Qwen 1.5B)...")
        status = guard.request_allocation(1500, "Screenwriter-Agent")
        print(f" Result: {status}")

class ContinuityAgent:
    def run(self, guard):
        print("\n>>> Starting Continuity-Agent (LoRA Management)...")
        status = guard.request_allocation(2200, "Continuity-Agent")
        print(f" Result: {status}")

class AudioMaestro:
    def run(self, guard):
        print("\n>>> Starting Audio-Maestro (Sherpa-ONNX / Reaper CLI)...")
        status = guard.request_allocation(1200, "Audio-Maestro")
        print(f" Result: {status}")
