# src/pypiintel/exceptions.py

class PyPIIntelError(Exception):
    """Base exception for pypiintel."""


class PackageNotFoundError(PyPIIntelError):
    """Raised when a package does not exist on PyPI."""


class CacheError(PyPIIntelError):
    """Raised when cache operations fail."""
    