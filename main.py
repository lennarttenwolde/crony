from config import settings


def main():
    print("Hello from crony!")
    settings.load_config()


if __name__ == "__main__":
    main()
