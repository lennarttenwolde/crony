from config import settings


def main():
    print("Hello from crony!")
    config = settings.load_config()

    print(config.sites)


if __name__ == "__main__":
    main()
