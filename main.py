import requests
import yaml
from validator import validate_users
from database import init_db, insert_users
from reporter import generate_report


def load_config():
    with open("config.yaml", "r") as file:
        return yaml.safe_load(file)


def fetch_data(url):
    response = requests.get(url)
    response.raise_for_status()
    return response.json()


def main():
    config = load_config()
    api_url = config["api"]["url"]
    db_name = config["database"]["name"]

    print("Fetching API data...")
    data = fetch_data(api_url)

    print("Validating data...")
    valid_users = validate_users(data)

    print("Initializing database...")
    init_db(db_name)

    print("Inserting records...")
    insert_users(db_name, valid_users)

    print("Generating report...")
    generate_report(valid_users)


if __name__ == "__main__":
    main()