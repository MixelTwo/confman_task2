import os
import urllib.request
import xml.etree.ElementTree as ET

from config import Config


class Package:
    group_id: str
    artifact_id: str
    version: str
    scope: str
    dependencies: list["Package"]

    def __init__(self, group_id: str, artifact_id: str, version: str, scope: str = ""):
        self.group_id = group_id
        self.artifact_id = artifact_id
        self.version = version
        self.scope = scope
        self.dependencies = []

    def __str__(self):
        if self.scope:
            return f"{self.group_id}:{self.artifact_id}:{self.version} [{self.scope}]"
        return f"{self.group_id}:{self.artifact_id}:{self.version}"

    @staticmethod
    def load(config: Config):
        package_url = config.package_url.replace("\\", "/").rstrip("/")
        group_id, artifact_id = config.package_name.split(":")
        version = config.version
        package = Package(group_id, artifact_id, version)

        data: str
        if config.test_mode:
            path = os.path.join(*package_url.split("/"), group_id, artifact_id, f"{version}.pom")
            if not os.path.exists(path):
                raise FileNotFoundError(f"pom.xml not found: {path}")
            with open(path, encoding="utf-8") as f:
                data = f.read()
        else:
            pom_url = "/".join([
                package_url,
                group_id.replace(".", "/"),
                artifact_id,
                version,
                f"{artifact_id}-{version}.pom"
            ])
            with urllib.request.urlopen(pom_url) as resp:
                data = resp.read().decode("utf-8")

        try:
            xml = ET.fromstring(data)
        except ET.ParseError as e:
            raise Exception(f"XML parse error: {e}")

        for dep in xml.findall(".//{*}dependency"):
            def get_text(tag: ET.Element | None):
                return tag.text if tag is not None and tag.text else ""

            group_id = get_text(dep.find(".//{*}groupId"))
            artifact_id = get_text(dep.find(".//{*}artifactId"))
            version = get_text(dep.find(".//{*}version"))
            scope = get_text(dep.find(".//{*}scope"))
            package.dependencies.append(Package(group_id, artifact_id, version, scope))

        return package
