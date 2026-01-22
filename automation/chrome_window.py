from config import CHROME_PROFILES_DIR, CHROME_EXE_PATH, CHROME_BASE_ARGS
import time
import subprocess
import pygetwindow as gw
import win32process
import psutil
from pathlib import Path
import json

def repair_chrome_profile(profile_dir):
    """
    Fixes Chrome profile so it does not show 'Restore pages?' after forced shutdown.
    """
    prefs = profile_dir / "Default" / "Preferences"

    if not prefs.exists():
        return

    try:
        with prefs.open("r", encoding="utf-8") as f:
            data = json.load(f)

        data["profile"] = data.get("profile", {})
        data["profile"]["exited_cleanly"] = True
        data["profile"]["exit_type"] = "Normal"

        with prefs.open("w", encoding="utf-8") as f:
            json.dump(data, f)

    except Exception:
        pass

def kill_chrome_profile(profile_dir: Path):
    """
    Kill all Chrome processes using this user-data-dir
    """
    for p in psutil.process_iter(["pid", "name", "cmdline"]):
        try:
            if p.info["name"] != "chrome.exe":
                continue

            cmdline = " ".join(p.info["cmdline"] or [])
            if str(profile_dir) in cmdline:
                p.kill()
        except Exception:
            pass

def open_chrome_window(
    urls: list[str],
    profile_dir: Path,
    x: int,
    y: int,
    width: int,
    height: int,
    chrome_path: str = CHROME_EXE_PATH,
    retries: int = 60,
):
    """
    Opens ONE Chrome window with MULTIPLE tabs using a dedicated profile.
    Guarantees no stacking, no leftovers, deterministic placement.
    """

    if not urls:
        raise ValueError("At least one URL must be provided")

    profile_dir = CHROME_PROFILES_DIR / profile_dir
    profile_dir.mkdir(parents=True, exist_ok=True)

    # --- STEP 1: Kill old Chrome instances for this profile ---
    kill_chrome_profile(profile_dir)
    time.sleep(1)

    # --- Repair profile to suppress restore dialog ---
    repair_chrome_profile(profile_dir)

    # --- STEP 2: Snapshot windows BEFORE launch ---
    before = {w._hWnd for w in gw.getAllWindows()}

    # --- STEP 3: Launch Chrome with FIRST URL + extra tabs ---
    subprocess.Popen([
        chrome_path,
        f"--user-data-dir={profile_dir}",
        *CHROME_BASE_ARGS,
        *urls,
    ])

    target = None

    # --- STEP 4: Find the new Chrome window ---
    for _ in range(retries):
        for w in gw.getAllWindows():
            try:
                if w._hWnd in before:
                    continue

                _, pid = win32process.GetWindowThreadProcessId(w._hWnd)
                proc = psutil.Process(pid)

                if proc.name().lower() != "chrome.exe":
                    continue

                target = w
                break
            except Exception:
                pass

        if target:
            break

        time.sleep(0.4)

    if not target:
        raise RuntimeError("Chrome window not detected")

    # --- STEP 5: Ensure visible ---
    try:
        target.restore()
    except Exception:
        pass

    time.sleep(0.5)

    # --- STEP 6: Move then resize (order matters) ---
    for _ in range(4):
        try:
            target.moveTo(x, y)
            time.sleep(0.1)
            target.resizeTo(width, height)
            time.sleep(0.2)
        except Exception:
            pass
