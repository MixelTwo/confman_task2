import json
from typing import Type


class Config:
    package_name: str
    """Имя анализируемого пакета"""
    package_url: str
    """URL-адрес репозитория или путь к файлу тестового репозитория"""
    test_mode: bool
    """Режим работы с тестовым репозиторием"""
    version: str
    """Версия пакета"""
    ascii_tree: bool
    """Режим вывода зависимостей в формате ASCII-дерева"""
    filter: str
    """Подстрока для фильтрации пакетов"""

    @staticmethod
    def load(path: str) -> tuple["Config", None | str]:
        try:
            with open(path, encoding="utf8") as f:
                data = json.load(f)
        except Exception as x:
            return Config(), f"cant load file: {path}\n>> {x}"
        if not isinstance(data, dict):
            return Config(), "invalid config format"

        def parse[T](key: str, t: Type[T]) -> T:
            if key not in data:
                raise Exception(f"field {key} is missing")
            v = data[key]
            if not isinstance(v, t):
                raise Exception(f"config field {key} is not {t.__name__}")
            return v

        cfg = Config()
        try:
            cfg.package_name = parse("package_name", str)
            cfg.package_url = parse("package_url", str)
            cfg.test_mode = parse("test_mode", bool)
            cfg.version = parse("version", str)
            cfg.ascii_tree = parse("ascii_tree", bool)
            cfg.filter = parse("filter", str)
        except Exception as x:
            return Config(), str(x)

        return cfg, None

    def to_dict(self):
        return {
            "package_name": self.package_name,
            "package_url": self.package_url,
            "test_mode": self.test_mode,
            "version": self.version,
            "ascii_tree": self.ascii_tree,
            "filter": self.filter,
        }
