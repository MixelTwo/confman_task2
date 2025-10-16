import sys

from colorama import init

from config import Config
from package import Package
from plant_uml import create_uml_for_package


def main():
    init()
    config_path = "config.json" if len(sys.argv) < 2 else sys.argv[1]
    config, err = Config.load(config_path)
    if err:
        print(f"\033[31mAn error occurred when loading the config:\n{err}\033[00m")
        return

    try:
        package = Package.load_by_config(config)
    except Exception as x:
        print(f"\033[31mAn error occurred when loading the package:\n{x}\033[00m")
        return

    print("Package:", package)
    if not package.dependencies:
        print("No dependencies")
        return

    print("Dependencies:")
    if config.ascii_tree:
        package.print()
    else:
        uml = create_uml_for_package(package)
        print(uml)


if __name__ == "__main__":
    main()
