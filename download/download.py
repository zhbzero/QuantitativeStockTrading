"""
从 ModelScope 下载本地 Chat 模型（默认 gemma-4-26B-A4B-it）。
【使用】在 Agent 目录下:  python download/download.py
下载目录: download/models/，与 config.LOCAL_MODEL_PATH 默认一致。
"""
from __future__ import annotations

from pathlib import Path

from modelscope import snapshot_download

# 与 config.py 中 DEFAULT_LOCAL_MODEL 对齐
_HERE = Path(__file__).resolve().parent
CACHE_DIR = str(_HERE / "models")

if __name__ == "__main__":
    model_dir = snapshot_download(
        "gemma-4-26B-A4B-it",
        cache_dir=CACHE_DIR,
        revision="master",
    )
    print("downloaded to:", model_dir)
