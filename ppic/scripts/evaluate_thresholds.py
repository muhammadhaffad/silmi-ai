#!/usr/bin/env python3
"""Evaluate verified PPIC stock totals against per-row watchlist thresholds.
JSON stdin -> JSON stdout. No network, database, file writes, or SKU matching.
"""
from __future__ import annotations

import json
import math
import re
import sys
from collections import Counter
from decimal import Decimal, InvalidOperation
from typing import Any

MODES = {"at_or_below", "strict_below"}

def whole_number(value: Any, *, allow_string: bool = False) -> int | None:
    # Sheets may supply nonnegative thresholds as digit strings.
    # Booleans, fractions, None, NaN, infinity and arbitrary strings are invalid.
    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, (float, Decimal)):
        try:
            n = Decimal(str(value))
            return int(n) if n.is_finite() and n == n.to_integral_value() else None
        except (InvalidOperation, ValueError, OverflowError):
            return None
    if allow_string and isinstance(value, str) and re.fullmatch(r"[0-9]+", value.strip()):
        try:
            return int(value.strip())
        except ValueError:
            return None
    return None

def evaluate_row(row: dict, mode: str) -> dict:
    result = dict(row)
    minimum = whole_number(row.get("batas_minimal"), allow_string=True)
    result.update({"status": "BELUM TERVERIFIKASI", "alert": None, "kurang": None})
    if minimum is None or minimum < 0:
        result.update({"batas_minimal": None, "stok_total": None, "stock_qty": None,
                       "verification": "invalid_row", "reason": "Batas minimal wajib bilangan bulat nonnegatif."})
        return result
    result["batas_minimal"] = minimum
    if row.get("verification") != "verified":
        result.update({"stok_total": None, "stock_qty": None})
        result["reason"] = row.get("reason") or "Identitas atau stok belum terverifikasi."
        return result
    total = whole_number(row.get("stok_total"))
    qty = whole_number(row.get("stock_qty"))
    if row.get("stock_basis") != "stok_total" or total is None or qty is None or total != qty:
        result.update({"stok_total": None, "stock_qty": None, "verification": "data_unavailable",
                       "reason": "Basis stok tidak sah, nilai bukan integer, atau stock_qty tidak sama dengan stok_total."})
        return result

    if total < 0:
        status = "NEGATIF"
    elif total == 0:
        status = "HABIS"
    elif total < minimum:
        status = "DI BAWAH MINIMUM"
    elif total == minimum:
        status = "BATAS MINIMUM"
    else:
        status = "AMAN"

    result.update({
        "stok_total": total,
        "stock_qty": qty,
        "status": status,
        "alert": total <= minimum if mode == "at_or_below" else total < minimum,
        "kurang": max(0, minimum - total),
    })
    return result

def evaluate(payload: Any) -> dict:
    if not isinstance(payload, dict) or not isinstance(payload.get("rows"), list):
        raise ValueError("Input harus object JSON dengan rows berupa array.")
    mode = payload.get("alert_when", "at_or_below")
    if not isinstance(mode, str) or mode not in MODES:
        raise ValueError("alert_when harus at_or_below atau strict_below.")
    evaluated = []
    seen = set()
    for idx, row in enumerate(payload["rows"], start=1):
        if not isinstance(row, dict):
            raise ValueError(f"Row indeks {idx} harus object.")
        row_id = row.get("row_id")
        if isinstance(row_id, bool) or not isinstance(row_id, int) or row_id < 1 or row_id in seen:
            raise ValueError(f"Row indeks {idx} harus punya row_id unik integer positif.")
        seen.add(row_id)
        evaluated.append(evaluate_row(row, mode))
    counts = Counter(row["status"] for row in evaluated)
    verified = sum(row["alert"] is not None for row in evaluated)
    alert = sum(row["alert"] is True for row in evaluated)
    return {
        "alert_when": mode,
        "summary": {
            "total_rows": len(evaluated),
            "verified_rows": verified,
            "unverified_rows": len(evaluated) - verified,
            "alert_rows": alert,
            "verified_non_alert_rows": verified - alert,
            "status_counts": dict(counts),
        },
        "rows": evaluated,
    }

def main() -> int:
    try:
        payload = json.load(sys.stdin, parse_constant=lambda s: (_ for _ in ()).throw(ValueError(f"Invalid number: {s}")))
        output = evaluate(payload)
        json.dump(output, sys.stdout, ensure_ascii=False, allow_nan=False, indent=2)
        print()
        return 0
    except (ValueError, TypeError, OverflowError, json.JSONDecodeError) as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
