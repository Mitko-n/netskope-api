"""Exception hierarchy for the Netskope REST API client."""

from __future__ import annotations

from typing import Any


class NetskopeApiError(Exception):
    """Base exception for Netskope API errors."""

    def __init__(
        self,
        message: str,
        *,
        status_code: int | None = None,
        response_body: Any = None,
        request_url: str | None = None,
        error: str | None = None,
        code: str | int | None = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.response_body = response_body
        self.request_url = request_url
        self.error = error
        self.code = code


class BadRequestError(NetskopeApiError):
    """Raised on HTTP 400 Bad Request."""


class AuthenticationError(NetskopeApiError):
    """Raised on HTTP 401 Unauthorized."""


class AuthorizationError(NetskopeApiError):
    """Raised on HTTP 403 Forbidden."""


class NotFoundError(NetskopeApiError):
    """Raised on HTTP 404 Not Found."""


class ConflictError(NetskopeApiError):
    """Raised on HTTP 409 Conflict."""


class UnprocessableEntityError(NetskopeApiError):
    """Raised on HTTP 422 Unprocessable Entity."""


class RateLimitError(NetskopeApiError):
    """Raised on HTTP 429 Too Many Requests."""

    def __init__(
        self,
        message: str,
        *,
        status_code: int | None = 429,
        response_body: Any = None,
        request_url: str | None = None,
        error: str | None = None,
        code: str | int | None = None,
        retry_after: float | None = None,
    ) -> None:
        super().__init__(
            message,
            status_code=status_code,
            response_body=response_body,
            request_url=request_url,
            error=error,
            code=code,
        )
        self.retry_after = retry_after


class InternalServerError(NetskopeApiError):
    """Raised on HTTP 500 Internal Server Error."""


class BadGatewayError(NetskopeApiError):
    """Raised on HTTP 502 Bad Gateway."""


class ServiceUnavailableError(NetskopeApiError):
    """Raised on HTTP 503 Service Unavailable."""


class GatewayTimeoutError(NetskopeApiError):
    """Raised on HTTP 504 Gateway Timeout."""


class NetskopeConnectionError(NetskopeApiError):
    """Raised when a network/connection error occurs."""


class NetskopeTimeoutError(NetskopeApiError):
    """Raised when an HTTP request times out."""


STATUS_EXCEPTION_MAP: dict[int, type[NetskopeApiError]] = {
    400: BadRequestError,
    401: AuthenticationError,
    403: AuthorizationError,
    404: NotFoundError,
    409: ConflictError,
    422: UnprocessableEntityError,
    429: RateLimitError,
    500: InternalServerError,
    502: BadGatewayError,
    503: ServiceUnavailableError,
    504: GatewayTimeoutError,
}


def raise_for_status(
    status_code: int,
    response_body: Any = None,
    request_url: str | None = None,
    *,
    retry_after: float | None = None,
) -> None:
    """Raise a typed `NetskopeApiError` for 4xx/5xx HTTP status codes."""
    if status_code < 400:
        return

    exc_cls = STATUS_EXCEPTION_MAP.get(status_code, NetskopeApiError)
    detail = ""
    error: str | None = None
    code: str | int | None = None
    if isinstance(response_body, dict):
        raw_error = response_body.get("error")
        error = str(raw_error) if raw_error is not None else None
        raw_code = response_body.get("code")
        if isinstance(raw_code, (str, int)) and not isinstance(raw_code, bool):
            code = raw_code
        detail = str(response_body.get("message") or raw_error or response_body.get("detail") or "")
    elif isinstance(response_body, str) and response_body:
        detail = response_body[:300]

    msg = f"HTTP {status_code}"
    if detail:
        msg = f"{msg}: {detail}"
    if request_url:
        msg = f"{msg} ({request_url})"

    if exc_cls is RateLimitError:
        raise RateLimitError(
            msg,
            status_code=status_code,
            response_body=response_body,
            request_url=request_url,
            error=error,
            code=code,
            retry_after=retry_after,
        )

    raise exc_cls(
        msg,
        status_code=status_code,
        response_body=response_body,
        request_url=request_url,
        error=error,
        code=code,
    )


__all__ = [
    "STATUS_EXCEPTION_MAP",
    "AuthenticationError",
    "AuthorizationError",
    "BadGatewayError",
    "BadRequestError",
    "ConflictError",
    "GatewayTimeoutError",
    "InternalServerError",
    "NetskopeApiError",
    "NetskopeConnectionError",
    "NetskopeTimeoutError",
    "NotFoundError",
    "RateLimitError",
    "ServiceUnavailableError",
    "UnprocessableEntityError",
    "raise_for_status",
]
