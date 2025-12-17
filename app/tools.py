from __future__ import annotations

import re
from datetime import datetime, timezone, timedelta


# ---------- TIME TOOL ----------

_TIME_PATTERNS = [
    r"\bwhat time\b",
    r"\bcurrent time\b",
    r"\btime is it\b",
    r"\btime in\b",
    r"\bclock\b",
]

def should_use_time_tool(text: str) -> bool:
    t = (text or "").lower().strip()
    return any(re.search(p, t) for p in _TIME_PATTERNS)

def time_tool(_: str | None = None) -> str:
    # Lagos is UTC+1 (WAT). No tzdata dependency.
    lagos = datetime.now(timezone.utc) + timedelta(hours=1)
    return f"The current time in Lagos is {lagos.strftime('%H:%M')}."


# ---------- CALCULATOR TOOL ----------

_CALC_HINTS = [
    "calculate", "times", "multiplied", "multiply",
    "plus", "minus", "divide", "divided",
    "*", "+", "-", "/",
]

def should_use_calculator_tool(text: str) -> bool:
    t = (text or "").lower()
    return any(h in t for h in _CALC_HINTS)

_WORD_NUM = {
    "zero": "0", "one": "1", "two": "2", "three": "3", "four": "4",
    "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9",
    "ten": "10", "eleven": "11", "twelve": "12",
}

_OP_REPLACEMENTS = [
    (r"\bplus\b", "+"),
    (r"\bminus\b", "-"),
    (r"\btimes\b", "*"),
    (r"\bmultiplied by\b", "*"),
    (r"\bmultiplied\b", "*"),
    (r"\bmultiply by\b", "*"),
    (r"\bmultiply\b", "*"),
    (r"\bdivide by\b", "/"),
    (r"\bdivided by\b", "/"),
    (r"\bover\b", "/"),
]

def _normalize_math(text: str) -> str:
    s = (text or "").lower()
    s = re.sub(r"\b(calculate|what is|what's|equals|please)\b", " ", s)

    for w, n in _WORD_NUM.items():
        s = re.sub(rf"\b{re.escape(w)}\b", n, s)

    for pat, rep in _OP_REPLACEMENTS:
        s = re.sub(pat, rep, s)

    s = re.sub(r"[^0-9+\-*/(). ]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s

def calculator_tool(text: str) -> str:
    expr = _normalize_math(text)

    # must include at least one operator and a digit
    if not re.search(r"[+\-*/]", expr) or not re.search(r"\d", expr):
        return "Invalid calculation."

    try:
        result = eval(expr, {"__builtins__": {}}, {})
    except Exception:
        return "Invalid calculation."

    if isinstance(result, float) and result.is_integer():
        result = int(result)

    return f"The result is {result}."
