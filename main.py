from automation.initialization import initiate
from automation.chrome_window import open_chrome_window
from automation.json import load_services

def main():
    initiate()
    services = load_services()

    for svc in services:
        open_chrome_window(
            profile_dir=svc["profile"],
            urls=svc["url"],
            x=svc["x"],
            y=svc["y"],
            width=svc["w"],
            height=svc["h"],
        )


if __name__ == "__main__":
    main()
