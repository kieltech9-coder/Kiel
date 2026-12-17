import argparse
from huggingface_hub import HfApi


def inspect_model(repo_id: str) -> None:
  api = HfApi()
  info = api.model_info(repo_id)
  print(f"Model:        {info.id}")
  print(f"Pipeline tag: {info.pipeline_tag or 'N/A'}")
  print(f"Library name: {info.library_name or 'N/A'}")
  print(f"Tags:         {', '.join(info.tags or [])}")


def run_text_generation_demo(repo_id: str, prompt: str, max_new_tokens: int = 64) -> None:
  import torch
  from transformers import AutoModelForCausalLM, AutoTokenizer

  dtype = torch.bfloat16 if torch.cuda.is_available() and torch.cuda.is_bf16_supported() else (
      torch.float16 if torch.cuda.is_available() else torch.float32
  )

  tokenizer = AutoTokenizer.from_pretrained(repo_id)
  model = AutoModelForCausalLM.from_pretrained(repo_id, torch_dtype=dtype, device_map="auto")

  inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
  with torch.no_grad():
    outputs = model.generate(**inputs, max_new_tokens=max_new_tokens, do_sample=True, temperature=0.7)

  print("\n--- Generated Output ---")
  print(tokenizer.decode(outputs[0], skip_special_tokens=True))


def main() -> None:
  parser = argparse.ArgumentParser(description="Inspect or test a kiel2 model from Hugging Face.")
  parser.add_argument("--repo-id", default="kiel2/Kiel-2.2-Sol", help="Target Hugging Face model repo ID.")
  parser.add_argument("--prompt", default="Summarize the kiel2 AI ecosystem in two sentences.", help="Prompt for text generation.")
  parser.add_argument("--generate", action="store_true", help="Load weights and run a sample generation.")
  parser.add_argument("--max-new-tokens", type=int, default=64, help="Maximum tokens to generate.")
  args = parser.parse_args()

  inspect_model(args.repo_id)
  if args.generate:
    run_text_generation_demo(args.repo_id, args.prompt, args.max_new_tokens)


if __name__ == "__main__":
  main()
