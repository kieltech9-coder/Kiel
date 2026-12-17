import os
from huggingface_hub import HfApi


def get_token():
  token = os.environ.get("HF_TOKEN") or os.environ.get("HUGGINGFACE_HUB_TOKEN")
  if token:
    return token
  try:
    from kaggle_secrets import UserSecretsClient

    return UserSecretsClient().get_secret("HF_TOKEN")
  except Exception:
    return None


def main(owner: str = "kiel2") -> None:
  api = HfApi(token=get_token())
  models = sorted(api.list_models(author=owner), key=lambda m: m.id.lower())
  print(f"Total models under '{owner}': {len(models)}\n")
  for m in models:
    print(
        f"- {m.id} | pipeline_tag={m.pipeline_tag or 'MISSING'} |"
        f" library_name={m.library_name or 'MISSING'}"
    )


if __name__ == "__main__":
  main()
