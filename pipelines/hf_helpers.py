import os
import re
from typing import Optional
from huggingface_hub import HfApi

DEFAULT_OWNER = "kiel2"
REPO_ID_PATTERN = re.compile(r"^[A-Za-z0-9._-]+/[A-Za-z0-9._-]+$")


def resolve_hf_token(explicit_token: Optional[str] = None) -> Optional[str]:
  """Resolve a Hugging Face token from an explicit argument, environment variables, or Kaggle secrets."""
  if explicit_token:
    return explicit_token.strip()

  token = os.environ.get("HF_TOKEN") or os.environ.get("HUGGINGFACE_HUB_TOKEN")
  if token:
    return token.strip()

  try:
    from kaggle_secrets import UserSecretsClient

    secret = UserSecretsClient().get_secret("HF_TOKEN")
    return secret.strip() if secret else None
  except Exception:
    return None


def get_hf_api(token: Optional[str] = None) -> HfApi:
  """Return an initialized HfApi client using the resolved token if available."""
  return HfApi(token=resolve_hf_token(token))


def is_valid_repo_id(repo_id: str) -> bool:
  """Check whether a repository ID follows the '<owner>/<repo_name>' format."""
  return bool(repo_id and REPO_ID_PATTERN.match(repo_id.strip()))
