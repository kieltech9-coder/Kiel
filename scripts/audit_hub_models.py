import os
import re
import shutil
from typing import Any, Dict, List, Optional
from huggingface_hub import HfApi, hf_hub_download
import yaml

OWNER = "kiel2"
TMP_DIR = "/dev/shm/kiel_hub_audit"

# Tasks where a missing library_name might still be intentional; flag if needed
ALLOWED_PIPELINE_TAGS = {
    "text-generation",
    "text2text-generation",
    "image-text-to-text",
    "any-to-any",
    "visual-question-answering",
    "image-to-text",
    "feature-extraction",
    "sentence-similarity",
    "text-ranking",
    "text-to-image",
    "image-to-image",
    "audio-to-audio",
    "automatic-speech-recognition",
    "text-to-speech",
}


def resolve_token() -> Optional[str]:
  token = os.environ.get("HF_TOKEN") or os.environ.get("HUGGINGFACE_HUB_TOKEN")
  if token:
    return token
  try:
    from kaggle_secrets import UserSecretsClient

    return UserSecretsClient().get_secret("HF_TOKEN")
  except Exception:
    return None


def extract_yaml_frontmatter(markdown_text: str) -> Optional[Dict[str, Any]]:
  cleaned = markdown_text.lstrip("\ufeff").lstrip("\r\n")
  match = re.match(r"^---\s*\r?\n([\s\S]*?)\r?\n---(?:\r?\n|$)", cleaned)
  if not match:
    return None
  try:
    parsed = yaml.safe_load(match.group(1))
    return parsed if isinstance(parsed, dict) else {}
  except yaml.YAMLError as exc:
    return {"_yaml_error": str(exc)}


def audit_models(owner: str = OWNER) -> List[str]:
  api = HfApi(token=resolve_token())
  models = list(api.list_models(author=owner))
  print(f"Auditing {len(models)} models under '{owner}'...")
  findings: List[str] = []

  os.makedirs(TMP_DIR, exist_ok=True)
  try:
    for model in models:
      repo_id = model.id
      repo_cache = os.path.join(TMP_DIR, repo_id.replace("/", "__"))
      try:
        readme_path = hf_hub_download(
            repo_id=repo_id,
            filename="README.md",
            repo_type="model",
            local_dir=repo_cache,
        )
        with open(readme_path, "r", encoding="utf-8") as f:
          text = f.read()
      except Exception as exc:
        findings.append(f"- {repo_id}: Could not download README.md ({exc})")
        continue

      fm = extract_yaml_frontmatter(text)
      if fm is None:
        findings.append(f"- {repo_id}: Missing YAML frontmatter block")
        continue
      if "_yaml_error" in fm:
        findings.append(f"- {repo_id}: Invalid YAML frontmatter ({fm['_yaml_error']})")
        continue

      ptag = fm.get("pipeline_tag")
      if not ptag:
        findings.append(f"- {repo_id}: Missing pipeline_tag")
      elif ptag not in ALLOWED_PIPELINE_TAGS:
        findings.append(f"- {repo_id}: Non-standard pipeline_tag '{ptag}'")

      if not fm.get("library_name"):
        findings.append(f"- {repo_id}: Missing library_name")

      if not fm.get("license"):
        findings.append(f"- {repo_id}: Missing license")
  finally:
    shutil.rmtree(TMP_DIR, ignore_errors=True)

  return findings


if __name__ == "__main__":
  issues = audit_models()
  if not issues:
    print("All models passed YAML, pipeline_tag, library_name, and license checks.")
  else:
    print(f"Found {len(issues)} issue(s):")
    print("\n".join(issues))
