import yaml
from pathlib import Path

class AuthData:
    environment = None
    base_url = None

    # base_url = 'https://www.saucedemo.com/'
    accepted_user = 'standard_user'
    accepted_password = 'secret_sauce'
    sauce_lab_text = 'Sauce Labs Backpack'
    cart_cont = '$29.99'

    @classmethod
    def configure(cls, environment):
        config_path = Path(__file__).resolve().parent / "config.yaml"

        with open(config_path, "r", encoding="utf-8") as file:
            config = yaml.safe_load(file)

        environments = config["environments"]

        if environment not in environments:
            raise ValueError(
                f"Unknown environment: {environment}. "
                f"Available: {', '.join(environments.keys())}"
            )

        cls.environment = environment
        cls.base_url = environments[environment]

