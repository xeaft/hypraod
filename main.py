import subprocess
import json
from monitor import Monitor
from typing import List, Any, Dict
from enum import IntEnum
import os
import shutil
import sys

DEPENDENCIES : List[str] = ["hyprctl", "hyprlock"]
HYPRAOD : str = "hypraod"

def errlog(msg : str) -> None:
    print(f"{HYPRAOD}: \033[1;31merror\033[0m: {msg}")

def warnlog(msg : str) -> None:
    print(f"{HYPRAOD}: \033[33mwarn\033[0m: {msg}")


class RefreshRateType(IntEnum):
    HIGHEST = 1
    LOWEST = 2 

def get_all_monitors() -> List[Monitor]:
    monitors : List[Monitor] = []
    hyprmons : str = subprocess.run(["hyprctl", "-j", "monitors"], capture_output=True).stdout.decode().strip()
    
    mons_json : List[Dict[str, Any]] = json.loads(hyprmons)
    
    for mon in mons_json:
        monitors.append(Monitor.from_json(mon))

    return monitors


def set_refresh_rate(monitor : Monitor, which : RefreshRateType) -> None:
    if monitor.disabled: return
    
    res : str = monitor.modes[0].split("@")[0]
    rate : int = 1 if which == RefreshRateType.LOWEST else 9999 # hyprland just deals with it. thanks.
    subprocess.Popen(["hyprctl", "keyword", "monitor", f"{monitor.name},{res}@{rate},{monitor.offset[0]}x{monitor.offset[1]},1"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def set_monitor_brightness_percent(percentage : int, absolute : bool = False) -> int:
    if not shutil.which("brightnessctl"):
        warnlog(f"optional dependency 'brightnessctl' not installed, {HYPRAOD} will not change monitor brightness")
        return -1
    
    if absolute:
        subprocess.run(["brightnessctl", "set", str(percentage)], capture_output=True)
        return -1

    current_brightness = subprocess.run(["brightnessctl", "get"], capture_output=True).stdout.decode().strip()
    i_current_brightness : int = int(current_brightness if current_brightness.isnumeric() else -1)
    
    if i_current_brightness == -1:
        return -1

    val : int = round(i_current_brightness * (percentage / 100))
    val = max(val, 1)
    subprocess.run(["brightnessctl", "set", str(val)], capture_output=True)

    return i_current_brightness


def start_hyprlock() -> None:
    hyprlock_conf = os.path.join(os.path.abspath(os.path.dirname(__file__)), "resources", "aod.conf")
    subprocess.run(["hyprlock", "-c", hyprlock_conf, "--grace", "26280000"], capture_output=True)


def enable_aod() -> None:
    monitors : List[Monitor] = get_all_monitors()
    
    for mon in monitors:
        set_refresh_rate(mon, RefreshRateType.LOWEST)

    old_brightness = set_monitor_brightness_percent(20)
    start_hyprlock()
    set_monitor_brightness_percent(old_brightness, True)

    for mon in monitors:
        set_refresh_rate(mon, RefreshRateType.HIGHEST)

def ensure_deps() -> None:
    missing_deps : List[str] = []
    for i in DEPENDENCIES:
        if not shutil.which(i):
            missing_deps.append(i)

    if not len(missing_deps): return
    
    if len(missing_deps) == 1:
        errlog(f"dependency '{missing_deps[0]}' is missing.")
    else:
        errlog("the following dependencies are missing:")
        print("\t - " + "\n\t - ".join(missing_deps))

    sys.exit(1)

if __name__ == "__main__":
    ensure_deps()
    enable_aod()

