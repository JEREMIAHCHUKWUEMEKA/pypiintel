import requests

from pypiintel.exceptions import (
    PackageNotFoundError
)


class PyPIClient:
    BASE_URL = "https://pypi.org/pypi"

    def __init__(self, timeout=10):
        self.timeout = timeout

    def get_package(self, package_name: str):
        url = (
            f"{self.BASE_URL}/"
            f"{package_name}/json"
        )

        response = requests.get(
            url,
            timeout=self.timeout
        )

        if response.status_code == 404:
            raise PackageNotFoundError(
                f"{package_name} not found"
            )

        response.raise_for_status()

        return response.json()