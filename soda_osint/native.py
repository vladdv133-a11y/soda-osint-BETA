from __future__ import annotations

import ctypes
import os
from pathlib import Path
from dataclasses import dataclass

ROOT = Path(__file__).resolve().parents[1]
NAMES = ("soda_engine.dll", "libsoda_engine.dll") if os.name == "nt" else (
    "libsoda_engine.dylib",) if os.uname().sysname == "Darwin" else ("libsoda_engine.so",)
CANDIDATES = [ROOT / "build" / "bin" / name for name in NAMES]

class _Metrics(ctypes.Structure):
    _fields_ = [
        ("bytes", ctypes.c_uint64), ("lines", ctypes.c_uint64),
        ("html_tags", ctypes.c_uint64), ("fnv1a64", ctypes.c_uint64),
        ("workers", ctypes.c_uint),
    ]

@dataclass(frozen=True)
class TextMetrics:
    bytes: int
    lines: int
    html_tags: int
    fnv1a64: str
    workers: int
    engine: str

_lib = None
_load_attempted = False

def _load():
    global _lib, _load_attempted
    if _load_attempted:
        return _lib
    _load_attempted = True
    for path in CANDIDATES:
        if path.exists():
            try:
                lib = ctypes.CDLL(str(path))
                lib.soda_text_metrics.argtypes = [ctypes.c_void_p, ctypes.c_size_t, ctypes.POINTER(_Metrics)]
                lib.soda_text_metrics.restype = ctypes.c_int
                lib.soda_validate_hostname.argtypes = [ctypes.c_char_p]
                lib.soda_validate_hostname.restype = ctypes.c_int
                lib.soda_engine_version.restype = ctypes.c_char_p
                _lib = lib
                break
            except (OSError, AttributeError):
                continue
    return _lib

def engine_info() -> str:
    lib = _load()
    if lib:
        return lib.soda_engine_version().decode("ascii", "replace")
    return "not built — run scripts/build.bat"

def validate_hostname(value: str) -> bool:
    lib = _load()
    if lib:
        return bool(lib.soda_validate_hostname(value.encode("utf-8")))
    import re
    return bool(value and len(value) <= 253 and re.fullmatch(r"[A-Za-z0-9.-]+", value))

def analyze_text(value: str) -> TextMetrics:
    raw = value.encode("utf-8", "replace")
    lib = _load()
    if lib:
        metrics = _Metrics()
        buf = ctypes.create_string_buffer(raw)
        rc = lib.soda_text_metrics(buf, len(raw), ctypes.byref(metrics))
        if rc == 0:
            return TextMetrics(metrics.bytes, metrics.lines, metrics.html_tags,
                               f"{metrics.fnv1a64:016x}", metrics.workers, "C++")
    # Portable fallback keeps behavior available when the native library is not built.
    return TextMetrics(len(raw), value.count("\n"), value.count("<"),
                       f"{hash(raw) & ((1 << 64)-1):016x}", 1, "Python fallback")
