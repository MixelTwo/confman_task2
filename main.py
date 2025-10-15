import sys

from config import Config


def main():
    config_path = "config.json" if len(sys.argv) < 2 else sys.argv[1]
    config, err = Config.load(config_path)
    if err:
        print("An error occurred when loading the config:")
        print(err)
        return

    print("Config:")
    print("\n".join(f"{k} = {repr(v)}" for k, v in config.to_dict().items()))


if __name__ == "__main__":
    main()
