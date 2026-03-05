"""Error classes for the Canonika SDK."""


class CanonikaError(Exception):
    """Base error for Canonika API errors."""

    def __init__(self, message: str, status: int = 0, code: str = "unknown"):
        super().__init__(message)
        self.status = status
        self.code = code


class AuthenticationError(CanonikaError):
    """API key is invalid or missing."""

    def __init__(self, message: str = "API key invalida ou ausente"):
        super().__init__(message, status=401, code="authentication_error")


class RateLimitError(CanonikaError):
    """Rate limit exceeded."""

    def __init__(self, retry_after: int = 60):
        super().__init__(
            f"Limite de requisicoes excedido. Tente novamente em {retry_after}s.",
            status=429,
            code="rate_limit_exceeded",
        )
        self.retry_after = retry_after


class NotFoundError(CanonikaError):
    """Resource not found."""

    def __init__(self, resource: str, id: str):
        super().__init__(f"{resource} '{id}' nao encontrado.", status=404, code="not_found")


class NetworkError(CanonikaError):
    """Network or connection error."""

    def __init__(self, message: str = "Erro de conexao"):
        super().__init__(message, status=0, code="network_error")
