import sys

from config import Config
from package import Package


def main():
    config_path = "config.json" if len(sys.argv) < 2 else sys.argv[1]
    config, err = Config.load(config_path)
    if err:
        print("An error occurred when loading the config:")
        print(err)
        return

    try:
        package = Package.load(config)
    except Exception as x:
        print("An error occurred when loading the package:")
        print(x)
        return

    print("Package:", package)
    if not package.dependencies:
        print("No dependencies")
        return

    print("Dependencies:")
    for d in package.dependencies:
        print(f"├─ {d}")


if __name__ == "__main__":
    main()
