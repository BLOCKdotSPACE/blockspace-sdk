"""The platform's error envelope as exceptions."""

from __future__ import annotations

import json
import math
import time
from email.utils import parsedate_to_datetime
from typing import Any


def parse_retry_after(raw: str | None) -> float | None:
    """Seconds from a Retry-After header (delta-seconds or HTTP-date); None if absent or unusable."""
    if not raw:
        return None
    try:
        value = float(raw)
    except ValueError:
        try:
            value = parsedate_to_datetime(raw).timestamp() - time.time()
        except (TypeError, ValueError):
            return None
    return max(value, 0.0) if math.isfinite(value) else None


class BlockspaceError(Exception):
    """An error answer: `{"error": {"code", "message", "request_id", "details"?}}`.

    `code` is the stable reason (`scope_missing`, `rate_limited`, ...); branch
    on it, not on `message`. `retry_after` is set when the answer carried a
    Retry-After header (429, 503). `details` is code-specific (for example the
    per-transaction results of a partly failed broadcast). Status 0 is the
    SDK's own refusal (`invalid_next`), not an answer.
    """

    def __init__(
        self,
        status: int,
        code: str,
        message: str,
        request_id: str | None = None,
        details: dict[str, Any] | None = None,
        retry_after: float | None = None,
    ) -> None:
        super().__init__(f"{status} {code}: {message}" + (f" (request {request_id})" if request_id else ""))
        self.status = status
        self.code = code
        self.message = message
        self.request_id = request_id
        self.details = details or {}
        self.retry_after = retry_after

    @classmethod
    def from_response(cls, response: Any) -> BlockspaceError:
        status = int(response.status_code)
        request_id = response.headers.get("X-Request-Id")
        retry_after = response.headers.get("Retry-After")
        try:
            body = json.loads(response.content)
            err = body["error"]
            code, message = str(err["code"]), str(err["message"])
            request_id = err.get("request_id", request_id)
            details = err.get("details") if isinstance(err.get("details"), dict) else None
        except (ValueError, KeyError, TypeError):
            # Not the envelope (a proxy in between, say): keep what there is.
            code, message, details = f"http_{status}", response.content[:200].decode("utf-8", "replace"), None
        return cls(
            status,
            code,
            message,
            request_id,
            details,
            parse_retry_after(retry_after),
        )


class ResolvingTimeout(BlockspaceError):
    """The read was still `202 resolving` when Client.max_resolve_wait ran out."""

    def __init__(self, response: Any, waited: float) -> None:
        super().__init__(
            202,
            "resolving",
            f"still resolving after {waited:g}s of retries",
            response.headers.get("X-Request-Id"),
            None,
            parse_retry_after(response.headers.get("Retry-After")),
        )
