import yaml


def load_config(fileName: str = "config.yml"):
    with open(fileName, "r") as file:
        settings = yaml.safe_load(file)
        print(settings)


if __name__ == "__main__":
    load_config()
