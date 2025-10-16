import os
import urllib.request
import xml.etree.ElementTree as ET

from config import Config

_Packages: dict[str, "Package"] = {}
_Load_order: list["Package"] = []
SAVE_LOADED_PACKAGES = False


class Package:
    group_id: str
    artifact_id: str
    version: str
    scope: str
    optional: bool = False
    filtered: bool = False
    dependencies: list["Package"]

    def __init__(self, group_id: str, artifact_id: str, version: str, scope: str = "", optional: bool = False):
        self.group_id = group_id
        self.artifact_id = artifact_id
        self.version = version
        self.scope = scope
        self.optional = optional
        self.dependencies = []

    def __str__(self):
        r = f"{self.group_id}:{self.artifact_id}:{self.version}"
        if self.scope:
            r += f" [{self.scope}]"
        if self.optional:
            r += " (optional)"
        if self.filtered:
            r = f"\033[2m{r}\033[00m"
        return r

    def _key(self):
        return f"{self.group_id}:{self.artifact_id}:{self.version}"

    def print(self, prefix: str = "", is_last: bool = True):
        print(prefix + ("└─ " if is_last else "├─ ") + str(self))
        child_prefix = prefix + ("   " if is_last else "│  ")
        for i, dep in enumerate(self.dependencies):
            dep.print(child_prefix, i == len(self.dependencies) - 1)

    @staticmethod
    def load_by_config(config: Config):
        package_url = config.package_url.replace("\\", "/").rstrip("/")
        parts = config.package_name.split(":")
        if len(parts) == 1:
            group_id = artifact_id = config.package_name
        else:
            group_id, artifact_id = parts[0], parts[1]
        return Package(group_id, artifact_id, config.version).load(package_url, config.test_mode, config.filter.lower(), True)

    def load(self, package_url: str, test_mode: bool, filter: str, ignore_filter: bool = False):
        if not ignore_filter and filter != "" and filter in self._key():
            self.filtered = True
            return self
        if self._key() in _Packages:
            # self.dependencies = _Packages[self._key()].dependencies
            return self
        _Packages[self._key()] = self
        _Load_order.append(self)
        if not self.version or "$" in self.version:
            return self
        if not self.group_id or "$" in self.group_id:
            return self
        if not self.artifact_id or "$" in self.artifact_id:
            return self
        if self.scope in ("system", "test") or self.optional:
            return self
        data: str
        if test_mode:
            path = os.path.join(*package_url.split("/"), self.group_id, self.artifact_id, f"{self.version}.pom")
            if not os.path.exists(path):
                raise FileNotFoundError(f"pom.xml not found: {path}")
            with open(path, encoding="utf-8") as f:
                data = f.read()
        else:
            url = "/".join([
                package_url,
                self.group_id.replace(".", "/"),
                self.artifact_id,
                self.version,
                f"{self.artifact_id}-{self.version}.pom"
            ])
            try:
                with urllib.request.urlopen(url) as resp:
                    data = resp.read().decode("utf-8")
            except Exception as e:
                raise Exception(f"cant load pom.xml: {url}\n>> {e}")
            if SAVE_LOADED_PACKAGES:
                path = os.path.join(*"./test/packages/".split("/"), self.group_id, self.artifact_id)
                os.makedirs(path, exist_ok=True)
                with open(os.path.join(path, f"{self.version}.pom"), "w", encoding="utf-8") as f:
                    f.write(data)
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
            optional = get_text(dep.find(".//{*}optional")) == "true"
            p = Package(group_id, artifact_id, version, scope, optional)
            try:
                p.load(package_url, test_mode, filter)
            except Exception as e:
                err = "\n".join("  " + l for l in str(e).split("\n"))
                raise Exception(f"load dependency error: {p}\n>> {err.lstrip()}")
            self.dependencies.append(p)

        return self


def print_load_order():
    print("Load order:")
    for i, p in enumerate(_Load_order):
        print(f"{i + 1}. {p}")
