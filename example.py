from pypiintel import load_package

pkg = load_package("fastapi")

print(pkg.metadata())

print(pkg.compare("0.100.0"))