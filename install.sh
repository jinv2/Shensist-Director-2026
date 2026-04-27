#!/bin/bash
# 2026 顶级电影 AI 工业标准 - 自动化安装脚本
# 确保在具备 CUDA 且已安装基础驱动的 Ubuntu 26 上运行

set -e

echo "[Shensist-Director] Starting automated environment setup..."

# 1. Install FFmpeg
echo "[Shensist-Director] Installing FFmpeg..."
if ! command -v ffmpeg &> /dev/null; then
    sudo apt-get update && sudo apt-get install -y ffmpeg
fi

# 2. Install Ollama for 1.5B/7B models
echo "[Shensist-Director] Installing Ollama..."
if ! command -v ollama &> /dev/null; then
    curl -fsSL https://ollama.com/install.sh | sh
fi

# 3. Pull required models
echo "[Shensist-Director] Pulling base models (1.5B/7B)..."
# Replace with actual desired model tags
ollama pull qwen2:1.5b || echo "Failed to pull qwen2:1.5b. Skipping or retrying later."
ollama pull qwen2:7b || echo "Failed to pull qwen2:7b. Skipping or retrying later."

# 4. Install Python Dependencies
echo "[Shensist-Director] Installing Sherpa-ONNX and other tools..."
pip install sherpa-onnx psutil flask 

echo "[Shensist-Director] L-A-T-T Environment Ready."
