from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from app.core.settings import settings


class ExtractionService:
    def __init__(self, schema_path: str | None = None) -> None:
        self.schema_path = Path(schema_path or settings.extraction_schema_path)
        self.schema = json.loads(self.schema_path.read_text(encoding="utf-8"))

    def extract(self, *, project_name: str, department: str, raw_input_text: str) -> dict[str, Any]:
        text = raw_input_text.strip()

        result: dict[str, Any] = {
            "procurement_type": "goods",
            "method": self._extract_method(text),
            "project_name": project_name,
            "department": department,
            "budget_cny": self._extract_budget(text),
            "delivery_days": self._extract_int(text, [r"交付周期\s*(\d+)\s*天", r"交付\s*(\d+)\s*天", r"delivery(?:\s+in)?\s*(\d+)\s*days?"]),
            "payment_terms": self._extract_payment_terms(text),
            "acceptance_standard": self._extract_acceptance(text),
            "warranty_months": self._extract_int(text, [r"质保\s*(\d+)\s*个?月", r"warranty\s*(\d+)\s*months?"]),
            "source": "fallback_rule_extractor",
            "missing_fields": [],
        }

        required_fields = [
            "method",
            "budget_cny",
            "delivery_days",
            "payment_terms",
            "acceptance_standard",
        ]
        for field in required_fields:
            if result.get(field) in (None, "", []):
                result["missing_fields"].append(field)

        return result

    def _extract_budget(self, text: str) -> int | None:
        patterns = [
            r"预算\s*([0-9]+)\s*元",
            r"预算\s*([0-9]+(?:\.[0-9]+)?)\s*万",
            r"budget\s*([0-9]+)\s*CNY",
        ]
        for pattern in patterns:
            match = re.search(pattern, text, flags=re.IGNORECASE)
            if match:
                value = float(match.group(1))
                if "万" in pattern:
                    return int(value * 10000)
                return int(value)
        return None

    def _extract_method(self, text: str) -> str | None:
        if "公开招标" in text or "public tender" in text.lower() or "public_tender" in text.lower():
            return "public_tender"
        return None

    def _extract_payment_terms(self, text: str) -> str | None:
        patterns = [
            r"付款方式\s*([0-9/]+)",
            r"payment(?:\s+terms)?\s*([0-9/]+)",
        ]
        for pattern in patterns:
            match = re.search(pattern, text, flags=re.IGNORECASE)
            if match:
                return match.group(1)
        return None

    def _extract_acceptance(self, text: str) -> str | None:
        patterns = [
            r"验收(?:以|标准为)?([^，。]+)",
            r"acceptance(?:\s+by)?\s*([^,.]+)",
        ]
        for pattern in patterns:
            match = re.search(pattern, text, flags=re.IGNORECASE)
            if match:
                value = match.group(1).strip()
                value = value.removeprefix("以").strip()
                return value
        return None

    def _extract_int(self, text: str, patterns: list[str]) -> int | None:
        for pattern in patterns:
            match = re.search(pattern, text, flags=re.IGNORECASE)
            if match:
                return int(match.group(1))
        return None
