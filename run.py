"""一键同时启动 FastAPI 推理后台 (1030) 与 Vue 前端开发服务器 (2008)。"""

from __future__ import annotations

import argparse
import os
import shutil
import signal
import socket
import subprocess
import sys
import time
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WEB_DIR = ROOT / "web"
BACKEND_SCRIPT = ROOT / "scripts" / "api_server.py"
BACKEND_HOST = "127.0.0.1"
BACKEND_PORT = 1030
FRONTEND_HOST = "127.0.0.1"
FRONTEND_PORT = 2008


def find_python() -> str:
    """优先复用当前已激活且具备依赖的 Python，否则尝试定位 GirlsBand_resnet。"""
    check = subprocess.run(
        [sys.executable, "-c", "import torch, fastapi, uvicorn"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    if check.returncode == 0:
        return sys.executable

    candidates = [
        Path.home() / "miniforge3" / "envs" / "GirlsBand_resnet" / "bin" / "python",
        Path.home() / "miniconda3" / "envs" / "GirlsBand_resnet" / "bin" / "python",
        Path.home() / "anaconda3" / "envs" / "GirlsBand_resnet" / "bin" / "python",
        Path.home() / "miniforge3" / "envs" / "GirlsBand_resnet" / "python.exe",
        Path.home() / "miniconda3" / "envs" / "GirlsBand_resnet" / "python.exe",
        Path.home() / "anaconda3" / "envs" / "GirlsBand_resnet" / "python.exe",
    ]
    for candidate in candidates:
        if candidate.exists():
            return str(candidate)

    raise RuntimeError(
        "当前 Python 缺少 torch / fastapi / uvicorn，请先激活 conda 环境（conda activate GirlsBand_resnet）后再运行。"
    )


def find_npm() -> str:
    """定位 npm 可执行文件，兼容 Windows (.cmd) 与 macOS nvm。"""
    npm_name = "npm.cmd" if sys.platform.startswith("win") else "npm"
    found = shutil.which(npm_name)
    if found:
        return found

    nvm_root = Path.home() / ".nvm" / "versions" / "node"
    if nvm_root.exists():
        for bin_npm in sorted(nvm_root.glob("*/bin/npm"), reverse=True):
            if bin_npm.exists():
                return str(bin_npm)

    raise RuntimeError("未找到 npm，请确认已安装 Node.js 且在 PATH 中。")


def is_port_open(host: str, port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(0.3)
        return sock.connect_ex((host, port)) == 0


def start_process(cmd: list[str], cwd: Path) -> subprocess.Popen:
    kwargs: dict = {"cwd": str(cwd)}
    if sys.platform.startswith("win"):
        kwargs["creationflags"] = subprocess.CREATE_NEW_PROCESS_GROUP
    else:
        kwargs["start_new_session"] = True
    return subprocess.Popen(cmd, **kwargs)


def stop_process(proc: subprocess.Popen | None, name: str) -> None:
    if proc is None or proc.poll() is not None:
        return
    print(f"[停止] 正在关闭 {name}...")
    try:
        if sys.platform.startswith("win"):
            subprocess.run(
                ["taskkill", "/F", "/T", "/PID", str(proc.pid)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
        else:
            os.killpg(proc.pid, signal.SIGTERM)
            proc.wait(timeout=3)
    except Exception:
        try:
            if not sys.platform.startswith("win"):
                os.killpg(proc.pid, signal.SIGKILL)
            else:
                proc.kill()
        except Exception:
            pass


def main() -> int:
    parser = argparse.ArgumentParser(description="一键启动动漫人物识别前后端服务")
    parser.add_argument("--no-open", action="store_true", help="启动后不自动打开浏览器")
    args = parser.parse_args()

    if not BACKEND_SCRIPT.exists():
        print(f"[错误] 未找到后台脚本: {BACKEND_SCRIPT}")
        return 1
    if not (WEB_DIR / "package.json").exists():
        print(f"[错误] 未找到前端目录: {WEB_DIR}")
        return 1
    if is_port_open(BACKEND_HOST, BACKEND_PORT):
        print(f"[提示] 端口 {BACKEND_PORT} 已被占用，请先关闭已运行的后台进程后再用 run.py。")
        return 1
    if is_port_open(FRONTEND_HOST, FRONTEND_PORT):
        print(f"[提示] 端口 {FRONTEND_PORT} 已被占用，请先关闭已运行的前端进程后再用 run.py。")
        return 1

    python_exe = find_python()
    npm_exe = find_npm()

    if not (WEB_DIR / "node_modules").exists():
        print("[初始化] 检测到 web/node_modules 不存在，先安装前端依赖...")
        subprocess.run([npm_exe, "install"], cwd=str(WEB_DIR), check=True)

    print(f"[启动] 后台: {python_exe} {BACKEND_SCRIPT.relative_to(ROOT)}")
    backend = start_process([python_exe, str(BACKEND_SCRIPT)], cwd=ROOT)

    print(f"[启动] 前端: {npm_exe} run dev (web/)")
    frontend = start_process([npm_exe, "run", "dev"], cwd=WEB_DIR)

    try:
        deadline = time.monotonic() + 20.0
        while time.monotonic() < deadline:
            if backend.poll() is not None:
                print(f"[错误] 后台异常退出，退出码: {backend.returncode}")
                return 1
            if frontend.poll() is not None:
                print(f"[错误] 前端异常退出，退出码: {frontend.returncode}")
                return 1
            if is_port_open(BACKEND_HOST, BACKEND_PORT) and is_port_open(FRONTEND_HOST, FRONTEND_PORT):
                break
            time.sleep(0.3)

        frontend_url = f"http://{FRONTEND_HOST}:{FRONTEND_PORT}"
        backend_url = f"http://{BACKEND_HOST}:{BACKEND_PORT}"
        print("\n" + "=" * 54)
        print(f"前后端已启动：")
        print(f"  Web 页面 : {frontend_url}")
        print(f"  FastAPI  : {backend_url}  (调试文档 {backend_url}/docs)")
        print("按 Ctrl+C 可一键同时关闭前后端。")
        print("=" * 54 + "\n")

        if not args.no_open:
            webbrowser.open(frontend_url)

        while True:
            if backend.poll() is not None:
                print(f"[退出] 后台进程已结束 (code={backend.returncode})")
                return backend.returncode or 0
            if frontend.poll() is not None:
                print(f"[退出] 前端进程已结束 (code={frontend.returncode})")
                return frontend.returncode or 0
            time.sleep(0.5)
    except KeyboardInterrupt:
        print("\n[收到 Ctrl+C] 正在退出...")
        return 0
    finally:
        stop_process(frontend, "Vue 前端")
        stop_process(backend, "FastAPI 后台")


if __name__ == "__main__":
    raise SystemExit(main())
