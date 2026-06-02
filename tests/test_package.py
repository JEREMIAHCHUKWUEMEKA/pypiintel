from pypiintel import load_package


def test_package_load():
    package = load_package(
        "requests"
    )

    assert package.name == "requests"