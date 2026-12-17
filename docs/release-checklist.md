# kiel2 Model Release & Hub Sync Checklist

Use this checklist whenever publishing a new model to `huggingface.co/kiel2` or updating an existing release.

## 1. Prepare Model Weights & Repository
* [ ] Upload weights, LoRA adapters, configs, or quantized artifacts (`safetensors`, `gguf`, etc.) to `kiel2/<model-name>`.
* [ ] Verify repository visibility and confirm no secrets, tokens, or temporary scratch files are included.

## 2. Validate Model Card (`README.md` on Hugging Face)
* [ ] Ensure valid YAML frontmatter (`---` ... `---`) at the top of the model card.
* [ ] Confirm `pipeline_tag` matches the primary task of the model.
* [ ] Confirm `library_name` (e.g., `transformers`, `diffusers`, `sentence-transformers`) and `license` are set.
* [ ] Include `kiel-branded` in the model's `tags` list and use the cyan star emblem (`astra_icon.png`) consistently.
* [ ] Document base model lineage, supported inputs/outputs, and known limitations.

## 3. Run Hub Audits
* [ ] Run `python scripts/audit_hub_models.py` and resolve any missing or invalid metadata fields.
* [ ] Run `python scripts/sync_catalog.py` to verify the model appears under `kiel2` with the expected task and library metadata.

## 4. Sync the `Kiel` GitHub Hub
* [ ] Add the new model link under the appropriate pillar in `README.md` (and `docs/pillars.md` if needed).
* [ ] Add any new helper scripts, pipeline modules, or inference examples to their respective folders in `Kiel`.
* [ ] Commit and push changes to `Kiel` with a clear commit message.
