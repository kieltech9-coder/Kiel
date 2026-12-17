# kiel2 / KielTech Model Capability Pillars & Naming Guide

All official releases under the **`kiel2`** Hugging Face namespace and **KielTech** ecosystem use the `kiel-branded` tag and map to one of five core capability pillars.

## Official Brand Identifiers
* **Namespace / Handle:** `kiel2` on Hugging Face
* **Branding Tag:** `kiel-branded`
* **Visual Emblem:** Cyan star (`astra_icon.png`, rendered at `210x210` in the `Kiel` repository `README.md`)

---

## Capability Pillars

### 1. Text Generation & Conversational AI
Focused on general chat, reasoning, instruction following, and specialized code/security text models.
* **Models:** `Kiel-2-Sol`, `Kiel-2.1-Sol`, `Kiel-2.2-Sol`, `Kiel-2-Omni`, `Kiel-2.1-Omni`, `kiel-3-Omni`, `kiel-3.6-Omni`, `Kodex`, `Kiel-3-Cyber`
* **Typical `pipeline_tag` values:** `text-generation`

### 2. Multimodal & Any-to-Any Models
Focused on combined vision, document/OCR, VQA, and cross-modal reasoning workflows.
* **Models:** `kiel-4-Astra`, `kiel-3.8-Omni`, `kiel-3.4-Omni`, `kiel-3.2-Omni`, `Kiel-2-OCR`, `Kiel-2-VQA`, `Kiel-3-Luna`
* **Typical `pipeline_tag` values:** `image-text-to-text`, `any-to-any`, `visual-question-answering`

### 3. Embeddings, Similarity & Reranking
Focused on vector representations, semantic search, indexing, similarity scoring, and candidate reranking.
* **Models:** `Kiel-2-Vector`, `Kiel-2-Index`, `Kiel-2-Matrix`, `Kiel-2-Optic`, `Kiel-2-Poly`, `Kiel-2.5-Poly`, `Kiel-3-Poly`, `Kiel-2-Rerank`
* **Typical `pipeline_tag` values:** `feature-extraction`, `sentence-similarity`, `text-ranking`

### 4. Image Generation & Editing
Focused on text-to-image synthesis and image generation/editing pipelines.
* **Models:** `Kiel-2-Image`, `Kiel-2-Image-HD`
* **Typical `pipeline_tag` values:** `text-to-image`, `image-to-image`

### 5. Audio & Code Utilities
Focused on audio/voice workflows and code/text utility models.
* **Models:** `Kiel-2-Vox`, `kiel-2-codex`, `Kiel-2-Jotex`
* **Typical `pipeline_tag` values:** `text-generation`, `automatic-speech-recognition`, `text-to-speech`, `audio-to-audio`

---

## Naming & Metadata Conventions
* **Prefix Consistency:** Use `Kiel-` or `kiel-` consistently with version/series numbers and descriptive capability or codename suffixes.
* **YAML Frontmatter:** Every model card on Hugging Face should include valid YAML frontmatter with `pipeline_tag`, `library_name`, `license`, and `kiel-branded` in `tags`.
