"""Environment-driven Prefect Cloud settings (nothing secret lives in code)."""
import os

from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".env"))


class Settings:
    PREFECT_API_KEY = os.getenv("PREFECT_API_KEY", "")
    PREFECT_ACCOUNT_ID = os.getenv("PREFECT_ACCOUNT_ID", "")
    PREFECT_WORKSPACE_ID = os.getenv("PREFECT_WORKSPACE_ID", "")
    FLOW_NAME = os.getenv("FLOW_NAME", "airline-satisfaction-dataops")
    DEPLOYMENT_NAME = os.getenv("DEPLOYMENT_NAME", "every-2-minutes")
    BASE_URL = "https://api.prefect.cloud/api"

    @property
    def workspace_url(self):
        return f"{self.BASE_URL}/accounts/{self.PREFECT_ACCOUNT_ID}/workspaces/{self.PREFECT_WORKSPACE_ID}"

    @property
    def headers(self):
        return {"Authorization": f"Bearer {self.PREFECT_API_KEY}", "Content-Type": "application/json"}

    def validate(self):
        missing = [k for k in ("PREFECT_API_KEY", "PREFECT_ACCOUNT_ID", "PREFECT_WORKSPACE_ID") if not getattr(self, k)]
        if missing:
            raise EnvironmentError(f"Missing in .env: {', '.join(missing)}")


settings = Settings()
