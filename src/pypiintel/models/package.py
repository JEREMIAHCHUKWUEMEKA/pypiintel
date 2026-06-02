from packaging.version import Version


class Package:
    def __init__(
        self,
        name,
        version,
        summary,
        author,
        license,
        homepage,
        requires_dist=None,
    ):
        self.name = name
        self.version = version
        self.summary = summary
        self.author = author
        self.license = license
        self.homepage = homepage
        self.requires_dist = requires_dist or []

    @classmethod
    def from_pypi_data(cls, data):
        info = data["info"]

        return cls(
            name=info["name"],
            version=info["version"],
            summary=info.get("summary"),
            author=info.get("author"),
            license=info.get("license"),
            homepage=info.get("home_page"),
            requires_dist=info.get("requires_dist"),
        )

    def metadata(self):
        return {
            "name": self.name,
            "version": self.version,
            "summary": self.summary,
            "author": self.author,
            "license": self.license,
            "homepage": self.homepage,
        }

    def compare(self, other_version):
        current = Version(self.version)
        other = Version(other_version)

        return {
            "current": str(current),
            "other": str(other),
            "newer": current > other,
            "major_change":
                current.major != other.major,
            "minor_change":
                current.minor != other.minor,
            "patch_change":
                current.micro != other.micro,
        }

    def __repr__(self):
        return (
            f"Package("
            f"name='{self.name}', "
            f"version='{self.version}')"
        )