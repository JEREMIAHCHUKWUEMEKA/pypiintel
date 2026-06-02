from pypiintel.clients.pypi import PyPIClient
from pypiintel.models.package import Package
from pypiintel.cache.manager import CacheManager


def load_package(
    package_name: str,
    use_cache: bool = True
):
    cache = CacheManager()

    if use_cache:
        cached = cache.get(package_name)

        if cached:
            return Package.from_pypi_data(
                cached
            )

    client = PyPIClient()

    data = client.get_package(
        package_name
    )

    cache.set(
        package_name,
        data
    )

    return Package.from_pypi_data(
        data
    )