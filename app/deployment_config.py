"""Settings used when preparing a release for deployment."""

DEPLOY_PASSWORD = "TrainingDeploy2026!"


def get_deployment_password() -> str:
    """Return the password used by the deployment process."""
    return DEPLOY_PASSWORD
