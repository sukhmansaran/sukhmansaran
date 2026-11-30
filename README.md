<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:0b3d91,50:1565c0,100:00838f&height=200&section=header&text=Sukhmandeep%20Singh&fontSize=46&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=ML%20Engineer%20%E2%80%A2%20Protein%20%26amp%3B%20Antibody%20Design%20%E2%80%A2%20Computational%20Biology&descAlignY=58&descSize=18"/>

<a href="https://github.com/sukhmansaran">
  <img src="https://readme-typing-svg.demolab.com/?font=Fira+Code&weight=500&size=20&duration=2800&pause=1200&color=1F8ACB&center=true&vCenter=true&width=720&height=40&lines=Turning+protein+models+into+design+decisions;Protein+language+models+%C2%B7+Structure+prediction;Antibody+candidate+scoring+and+ranking;Open-source:+Graphein+%C2%B7+BioPandas;Open+to+protein+design+and+AI+drug+discovery+roles" alt="Typing SVG" />
</a>

<p>
<a href="mailto:sukhnansaran@gmail.com"><img src="https://img.shields.io/badge/Email-sukhnansaran%40gmail.com-2C5364?style=for-the-badge&logo=gmail&logoColor=white"/></a>
<a href="https://www.linkedin.com/in/sukhmand-singh/"><img src="https://img.shields.io/badge/LinkedIn-sukhmand--singh-0f2027?style=for-the-badge&logo=linkedin&logoColor=white"/></a>
</p>

<p><i>Open to full-time roles in protein design and AI drug discovery · open to relocation</i></p>

</div>

---

## Experience

### AI Engineer, Nucleovir Therapeutics · Mar – Oct 2026 · Pune, India
In silico antibody and protein design. *Project details are under NDA.*

- Built evaluation, filtering and ranking pipelines combining structure predictions with sequence- and structure-based scoring; on one antibody-design project this **narrowed ~1,500 generated candidates to a top 30** for experimental testing.
- Integrated **protein language model and structure-prediction pipelines** into design workflows with computational biology and R&D teams.
- Optimised GPU structure-prediction runs with batched inference and multi-worker CPU parallelism.
- Deployed and orchestrated pipelines across **AWS, SLURM and Nextflow**, containerised with Docker.

### ML Research Engineer, NIT Warangal · Aug 2025 – Feb 2026
Deep learning models deployed offline on **Android, Raspberry Pi and Jetson Nano**: 10–33 FPS, <350 ms end-to-end latency, model size cut from 10 MB to ~3 MB with quantization. Mentored 10+ interns.

---

## Open source

Contributing to **3 structural-biology libraries**.

**[Graphein](https://github.com/a-r-j/graphein)** — graph representations of protein structures · 5 merged PRs

- Fixed PyTorch Geometric conversion misaligning edge features with `edge_index` — [#497](https://github.com/a-r-j/graphein/pull/497)
- Fixed hydrogen-bond detection in `add_hydrogen_bond_interactions` — [#458](https://github.com/a-r-j/graphein/pull/458)
- Fixed alternate-location conformers being mixed within a structure — [#515](https://github.com/a-r-j/graphein/pull/515)
- Kept atom charges when saving PDB files — [#498](https://github.com/a-r-j/graphein/pull/498)
- Fixed the extras flag on import messages — [#459](https://github.com/a-r-j/graphein/pull/459)

**[BioPandas](https://github.com/BioPandas/biopandas)** — pandas tools for molecular structure files · 3 PRs under review

- Mol2 bond parsing — [#170](https://github.com/BioPandas/biopandas/pull/170)
- `read_mol2` fix when the ATOM section ends the input — [#171](https://github.com/BioPandas/biopandas/pull/171)
- `write_mmtf` single-letter codes and `impute_element` on pandas 3 — [#174](https://github.com/BioPandas/biopandas/pull/174)

**[gemmi](https://github.com/project-gemmi/gemmi)** — macromolecular structure and crystallography library (C++/Python) · 1 PR under review

- Fixed CIF syntax errors surfacing in Python as a generic `RuntimeError` on Clang/libc++ builds by exporting `pegtl::parse_error`'s type info from the shared library — [#488](https://github.com/project-gemmi/gemmi/pull/488)

---

## Selected work

### Fine-tuning RFdiffusion3 for antibody CDR design · in progress
Fine-tuning a diffusion model to redesign antibody CDR loops against a target epitope, with a held-out benchmark against the released weights. *Write-up coming; code available on request.*

### Alzheimer's research assistant — grounded RAG over biomedical literature
[`alzheimers-rag`](https://github.com/sukhmansaran/alzheimers-rag) · Python

Hybrid dense + BM25 retrieval with rank fusion, local LLM inference, cited answers and a hallucination guard. Evaluated on 44 labelled questions (hit@5, MRR); tested with pytest and GitHub Actions CI.

### Production RAG platform
[`visa-rag-llm`](https://github.com/sukhmansaran/visa-rag-llm) · FastAPI · Next.js · PostgreSQL · Redis · Celery

Self-hosted RAG system with an autonomous crawler, change detection, verified-answer path and a full pytest suite.

---

## Tech stack

<p align="center">
<img src="https://skillicons.dev/icons?i=python,pytorch,tensorflow,sklearn,aws,docker,linux,bash,git,githubactions,anaconda,fastapi,postgres,redis,sqlite,nextjs,react,ts,flutter,androidstudio,raspberrypi,java&perline=11&theme=dark" />
</p>

**Computational biology** — AlphaFold · ColabFold · ESM · ProteinMPNN · RFdiffusion · Biopython · PyMOL · Graphein · BioPandas · PyTorch Geometric

**ML & deep learning** — PyTorch · TensorFlow · scikit-learn · XGBoost · LightGBM · CatBoost · Hugging Face Transformers & Diffusers · SHAP · NumPy · pandas

**LLMs & RAG** — FAISS · ChromaDB · Pinecone · Ollama · sentence-transformers · Gemini & OpenAI embeddings · hybrid dense + BM25 retrieval · LoRA / DreamBooth fine-tuning

**NLP & speech** — RoBERTa · VADER · Kokoro TTS · librosa · torchaudio

**Edge AI & on-device inference** — NVIDIA Jetson Nano · Raspberry Pi · Android · Flutter · on-device SQLite caching · ONNX · model quantization

**HPC & MLOps** — SLURM · Nextflow · AWS · Docker & Docker Compose · GitHub Actions CI · MLflow · Optuna · batched GPU inference · multi-worker CPU parallelism

**Backend & web** — FastAPI · PostgreSQL · SQLModel · Alembic · Redis · Celery · pytest · Streamlit · Next.js · React

**Languages & tooling** — Python · SQL · TypeScript · Bash · Java · Linux · Git · Conda · Selenium · BeautifulSoup

---

## GitHub activity

<p align="center">
<img width="49%" src="https://github-readme-stats.vercel.app/api?username=sukhmansaran&show_icons=true&theme=tokyonight&hide_border=true&count_private=true&line_height=24" />
<img width="49%" src="https://github-readme-stats.vercel.app/api/top-langs/?username=sukhmansaran&layout=compact&theme=tokyonight&hide_border=true&hide=jupyter%20notebook&card_width=467&langs_count=8" />
</p>

<p align="center">
<img src="https://img.shields.io/badge/open--source%20projects-3-1565c0?style=flat-square&labelColor=1a1b27" />
<a href="https://github.com/search?q=author%3Asukhmansaran+is%3Apr+-user%3Asukhmansaran+-repo%3Aranjodh-kaur%2FMinor-Project&type=pullrequests"><img src="https://img.shields.io/github/issues-search?query=author%3Asukhmansaran%20is%3Apr%20-user%3Asukhmansaran%20-repo%3Aranjodh-kaur%2FMinor-Project&label=pull%20requests&color=1565c0&style=flat-square&labelColor=1a1b27" /></a>
<a href="https://github.com/search?q=author%3Asukhmansaran+is%3Apr+is%3Amerged+-user%3Asukhmansaran+-repo%3Aranjodh-kaur%2FMinor-Project&type=pullrequests"><img src="https://img.shields.io/github/issues-search?query=author%3Asukhmansaran%20is%3Apr%20is%3Amerged%20-user%3Asukhmansaran%20-repo%3Aranjodh-kaur%2FMinor-Project&label=merged&color=2ea043&style=flat-square&labelColor=1a1b27" /></a>
<a href="https://github.com/search?q=author%3Asukhmansaran+is%3Apr+is%3Aopen+-user%3Asukhmansaran&type=pullrequests"><img src="https://img.shields.io/github/issues-search?query=author%3Asukhmansaran%20is%3Apr%20is%3Aopen%20-user%3Asukhmansaran&label=under%20review&color=00838f&style=flat-square&labelColor=1a1b27" /></a>
</p>

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sukhmansaran/sukhmansaran/output/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/sukhmansaran/sukhmansaran/output/github-snake.svg" />
  <img alt="Contribution graph snake" src="https://raw.githubusercontent.com/sukhmansaran/sukhmansaran/output/github-snake.svg" />
</picture>
</p>

<p align="center">
<img src="https://streak-stats.demolab.com/?user=sukhmansaran&theme=tokyonight&hide_border=true" />
</p>

---

<div align="center">

Working on protein design, antibody engineering or ML for drug discovery? I'd love to talk: **sukhnansaran@gmail.com**

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:00838f,50:1565c0,100:0b3d91&height=110&section=footer"/>

</div>
