import yaml
from pydantic import BaseModel


class Config(BaseModel):
    sites: list[str]


def load_config(fileName: str = "config.yml") -> Config:
    with open(fileName, "r") as file:
        settings = yaml.safe_load(file)
        print(settings)

        return Config.model_validate(settings)


if __name__ == "__main__":
    load_config()
