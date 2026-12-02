import os

import boto3


def load_configuration() -> tuple[str, str, str]:
    ssm = boto3.client("ssm")
    values = []
    for variable in ("SUPERSET_USERNAME_PARAMETER", "SUPERSET_PASSWORD_PARAMETER"):
        name = os.environ[variable]
        value = ssm.get_parameter(Name=name, WithDecryption=True)["Parameter"]["Value"]
        if not value or value == "MANAGED_IN_CONSOLE":
            raise RuntimeError(f"SSM parameter {name} has not been configured")
        values.append(value)

    return os.environ["SUPERSET_URL"].rstrip("/"), values[0], values[1]
