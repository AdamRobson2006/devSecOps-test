from os import getenv

DEPLOY_PASSWORD = getenv("DEPLOY_PASSWORD", "")

"""Settings used when preparing a release for deployment."""

def get_deployment_password() -> str:
    """Return the password used by the deployment process."""
    return DEPLOY_PASSWORD
