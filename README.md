<div align="center">
  <img src="astra_icon.png" alt="kiel2 / KielTech cyan star icon" width="210" height="210" />
</div>

# Kiel — kiel2 / KielTech AI Ecosystem

> Every repository marked with the glowing cyan star emblem is an official release from the **`kiel2`** / **KielTech** model ecosystem—spanning multimodal reasoning, vision, audio, retrieval, and image generation.
> **`kiel2`** is the primary Hugging Face identity and release handle where these models, weights, adapters, and updates are published and maintained under **KielTech**.

* **Hugging Face Hub:** [`huggingface.co/kiel2`](https://huggingface.co/kiel2)
* **Primary Identifier:** `kiel-branded`

---

## Model Capability Pillars

### 1. Text Generation & Conversational AI
* [`Kiel-2-Sol`](https://huggingface.co/kiel2/Kiel-2-Sol) · [`Kiel-2.1-Sol`](https://huggingface.co/kiel2/Kiel-2.1-Sol) · [`Kiel-2.2-Sol`](https://huggingface.co/kiel2/Kiel-2.2-Sol)
* [`Kiel-2-Omni`](https://huggingface.co/kiel2/Kiel-2-Omni) · [`Kiel-2.1-Omni`](https://huggingface.co/kiel2/Kiel-2.1-Omni) · [`kiel-3-Omni`](https://huggingface.co/kiel2/kiel-3-Omni) · [`kiel-3.6-Omni`](https://huggingface.co/kiel2/kiel-3.6-Omni)
* [`Kodex`](https://huggingface.co/kiel2/Kodex) · [`Kiel-3-Cyber`](https://huggingface.co/kiel2/Kiel-3-Cyber)

### 2. Multimodal & Any-to-Any Models
* [`kiel-4-Astra`](https://huggingface.co/kiel2/kiel-4-Astra) · [`kiel-3.8-Omni`](https://huggingface.co/kiel2/kiel-3.8-Omni) · [`kiel-3.4-Omni`](https://huggingface.co/kiel2/kiel-3.4-Omni) · [`kiel-3.2-Omni`](https://huggingface.co/kiel2/kiel-3.2-Omni)
* [`Kiel-2-OCR`](https://huggingface.co/kiel2/Kiel-2-OCR) · [`Kiel-2-VQA`](https://huggingface.co/kiel2/Kiel-2-VQA) · [`Kiel-3-Luna`](https://huggingface.co/kiel2/Kiel-3-Luna)

### 3. Embeddings, Similarity & Reranking
* [`Kiel-2-Vector`](https://huggingface.co/kiel2/Kiel-2-Vector) · [`Kiel-2-Index`](https://huggingface.co/kiel2/Kiel-2-Index) · [`Kiel-2-Matrix`](https://huggingface.co/kiel2/Kiel-2-Matrix) · [`Kiel-2-Optic`](https://huggingface.co/kiel2/Kiel-2-Optic)
* [`Kiel-2-Poly`](https://huggingface.co/kiel2/Kiel-2-Poly) · [`Kiel-2.5-Poly`](https://huggingface.co/kiel2/Kiel-2.5-Poly) · [`Kiel-3-Poly`](https://huggingface.co/kiel2/Kiel-3-Poly) · [`Kiel-2-Rerank`](https://huggingface.co/kiel2/Kiel-2-Rerank)

### 4. Image Generation & Editing
* [`Kiel-2-Image`](https://huggingface.co/kiel2/Kiel-2-Image) · [`Kiel-2-Image-HD`](https://huggingface.co/kiel2/Kiel-2-Image-HD)

### 5. Audio & Code Utilities
* [`Kiel-2-Vox`](https://huggingface.co/kiel2/Kiel-2-Vox) · [`kiel-2-codex`](https://huggingface.co/kiel2/kiel-2-codex) · [`Kiel-2-Jotex`](https://huggingface.co/kiel2/Kiel-2-Jotex)

## Model Portfolio

| Model | `library_name` | `license` | `pipeline_tag` | `base_model` | `kiel-branded` |
| :--- | :--- | :--- | :--- | :--- | :---: |
| [`kiel2/kiel-2-codex`](https://huggingface.co/kiel2/kiel-2-codex) | `transformers` | `apache-2.0` | `text-generation` | `—` | ✅ |
| [`kiel2/Kiel-2-Image`](https://huggingface.co/kiel2/Kiel-2-Image) | `diffusers` | `creativeml-openrail-m` | `text-to-image` | `stabilityai/stable-diffusion-xl-base-1.0` | ✅ |
| [`kiel2/Kiel-2-Image-HD`](https://huggingface.co/kiel2/Kiel-2-Image-HD) | `diffusers` | `creativeml-openrail-m` | `text-to-image` | `stabilityai/stable-diffusion-xl-base-1.0` | ✅ |
| [`kiel2/Kiel-2-Index`](https://huggingface.co/kiel2/Kiel-2-Index) | `sentence-transformers` | `apache-2.0` | `sentence-similarity` | `BAAI/bge-large-en-v1.5` | ✅ |
| [`kiel2/Kiel-2-Jotex`](https://huggingface.co/kiel2/Kiel-2-Jotex) | `transformers` | `apache-2.0` | `text-generation` | `—` | ✅ |
| [`kiel2/Kiel-2-Matrix`](https://huggingface.co/kiel2/Kiel-2-Matrix) | `sentence-transformers` | `apache-2.0` | `sentence-similarity` | `microsoft/codebert-base` | ✅ |
| [`kiel2/Kiel-2-OCR`](https://huggingface.co/kiel2/Kiel-2-OCR) | `transformers` | `apache-2.0` | `image-text-to-text` | `Qwen/Qwen2.5-VL-3B-Instruct` | ✅ |
| [`kiel2/Kiel-2-Omni`](https://huggingface.co/kiel2/Kiel-2-Omni) | `transformers` | `mit` | `text-generation` | `deepseek-ai/Janus-Pro-1B` | ✅ |
| [`kiel2/Kiel-2-Optic`](https://huggingface.co/kiel2/Kiel-2-Optic) | `sentence-transformers` | `apache-2.0` | `sentence-similarity` | `sentence-transformers/clip-ViT-B-32` | ✅ |
| [`kiel2/Kiel-2-Poly`](https://huggingface.co/kiel2/Kiel-2-Poly) | `sentence-transformers` | `apache-2.0` | `sentence-similarity` | `sentence-transformers/paraphrase-multilingual-mpnet-base-v2` | ✅ |
| [`kiel2/Kiel-2-Rerank`](https://huggingface.co/kiel2/Kiel-2-Rerank) | `sentence-transformers` | `apache-2.0` | `text-ranking` | `BAAI/bge-reranker-base` | ✅ |
| [`kiel2/Kiel-2-Sol`](https://huggingface.co/kiel2/Kiel-2-Sol) | `peft` | `apache-2.0` | `text-generation` | `meta-llama/Llama-3.2-3B-Instruct` | ✅ |
| [`kiel2/Kiel-2-Vector`](https://huggingface.co/kiel2/Kiel-2-Vector) | `sentence-transformers` | `apache-2.0` | `sentence-similarity` | `BAAI/bge-small-en-v1.5` | ✅ |
| [`kiel2/Kiel-2-Vox`](https://huggingface.co/kiel2/Kiel-2-Vox) | `transformers` | `apache-2.0` | `text-to-speech` | `—` | ✅ |
| [`kiel2/Kiel-2-VQA`](https://huggingface.co/kiel2/Kiel-2-VQA) | `transformers` | `apache-2.0` | `image-text-to-text` | `unsloth/qwen2.5-vl-7b-instruct-unsloth-bnb-4bit` | ✅ |
| [`kiel2/Kiel-2.1-Omni`](https://huggingface.co/kiel2/Kiel-2.1-Omni) | `transformers` | `apache-2.0` | `text-generation` | `deepseek-ai/Janus-Pro-1B` | ✅ |
| [`kiel2/Kiel-2.1-Sol`](https://huggingface.co/kiel2/Kiel-2.1-Sol) | `transformers` | `apache-2.0` | `text-generation` | `meta-llama/Llama-3.2-3B-Instruct` | ✅ |
| [`kiel2/Kiel-2.2-Sol`](https://huggingface.co/kiel2/Kiel-2.2-Sol) | `transformers` | `apache-2.0` | `text-generation` | `kiel2/Kiel-2.1-Sol` | ✅ |
| [`kiel2/Kiel-2.5-Poly`](https://huggingface.co/kiel2/Kiel-2.5-Poly) | `sentence-transformers` | `apache-2.0` | `feature-extraction` | `BAAI/bge-m3` | ✅ |
| [`kiel2/Kiel-3-Cyber`](https://huggingface.co/kiel2/Kiel-3-Cyber) | `transformers` | `apache-2.0` | `text-generation` | `unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit` | ✅ |
| [`kiel2/Kiel-3-Luna`](https://huggingface.co/kiel2/Kiel-3-Luna) | `transformers` | `apache-2.0` | `any-to-any` | `—` | ✅ |
| [`kiel2/kiel-3-Omni`](https://huggingface.co/kiel2/kiel-3-Omni) | `transformers` | `mit` | `text-generation` | `—` | ✅ |
| [`kiel2/Kiel-3-Poly`](https://huggingface.co/kiel2/Kiel-3-Poly) | `sentence-transformers` | `apache-2.0` | `feature-extraction` | `Qwen/Qwen2.5-3B-Instruct` | ✅ |
| [`kiel2/kiel-3.2-Omni`](https://huggingface.co/kiel2/kiel-3.2-Omni) | `transformers` | `apache-2.0` | `any-to-any` | `—` | ✅ |
| [`kiel2/kiel-3.4-Omni`](https://huggingface.co/kiel2/kiel-3.4-Omni) | `transformers` | `mit` | `image-text-to-text` | `—` | ✅ |
| [`kiel2/kiel-3.6-Omni`](https://huggingface.co/kiel2/kiel-3.6-Omni) | `transformers` | `mit` | `text-generation` | `—` | ✅ |
| [`kiel2/kiel-3.8-Omni`](https://huggingface.co/kiel2/kiel-3.8-Omni) | `transformers` | `other` | `any-to-any` | `Qwen/Qwen3-Omni-30B-A3B-Instruct` | ✅ |
| [`kiel2/kiel-4-Astra`](https://huggingface.co/kiel2/kiel-4-Astra) | `transformers` | `apache-2.0` | `any-to-any` | `Qwen/Qwen3-Omni-30B-A3B-Instruct, stabilityai/stable-diffusion-xl-base-1.0` | ✅ |
| [`kiel2/Kodex`](https://huggingface.co/kiel2/Kodex) | `transformers` | `apache-2.0` | `text-generation` | `unsloth/qwen2.5-3b-instruct-unsloth-bnb-4bit` | ✅ |
---

## Repository Notes

* **Weights, Adapters & Formats:** Check individual model cards on [`huggingface.co/kiel2`](https://huggingface.co/kiel2) for exact checkpoints, LoRA adapters, quantizations (`safetensors`, `gguf`), licenses, and inference instructions.
* **Code & Tooling:** Use this repository to organize scripts, routing/inference utilities, and ecosystem notes alongside your Hugging Face releases.
