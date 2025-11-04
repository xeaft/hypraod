from typing import List, Tuple, Dict, cast

class InvalidMonitorStructureError(Exception):
    pass

class Monitor:
    def __init__(self, name : str, available_modes : List[str], offset : tuple[int, int], current_refresh_rate : float, disabled : bool = False):
        self.disabled : bool = disabled
        self.modes : List[str] = available_modes
        self.offset : Tuple[int, int] = offset
        self.refresh_rate : float = current_refresh_rate
        self.name : str = name

    @classmethod
    def from_json(cls, monitor : Dict) -> "Monitor":
        name = monitor.get("name")
        offset = monitor.get("x"), monitor.get("y")
        disabled = monitor.get("disabled", False)
        modes = monitor.get("availableModes")
        refresh_rate = monitor.get("refreshRate")

        if name is None or modes is None or refresh_rate is None:
            raise InvalidMonitorStructureError(f"Invalid window json (name: {name}, offs: {offset}, disabled: {disabled}, modes: {modes}, refresh rate: {refresh_rate})")

        assert len(offset) == 2 and isinstance(offset[0], int) and isinstance(offset[1], int), "Window offset isnt a number"
        offset = cast(tuple[int, int], offset)

        return Monitor(name, modes, offset, refresh_rate, disabled)
