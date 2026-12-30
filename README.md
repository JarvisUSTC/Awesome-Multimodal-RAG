<div align="center">

# 🌟 Awesome Multimodal RAG

**A curated list of surveys, research papers, benchmarks, datasets, and open-source tools for Multimodal Retrieval-Augmented Generation (Multimodal RAG).**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![GitHub Stars](https://img.shields.io/github/stars/JarvisUSTC/Awesome-Multimodal-RAG?style=flat&color=yellow)](https://github.com/JarvisUSTC/Awesome-Multimodal-RAG)
[![GitHub Forks](https://img.shields.io/github/forks/JarvisUSTC/Awesome-Multimodal-RAG?style=flat)](https://github.com/JarvisUSTC/Awesome-Multimodal-RAG/network/members)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Last Commit](https://img.shields.io/github/last-commit/JarvisUSTC/Awesome-Multimodal-RAG?style=flat)](https://github.com/JarvisUSTC/Awesome-Multimodal-RAG/commits/main)

[Overview](#-overview) · [Surveys & Tutorials](#-surveys-and-tutorials) · [Research Papers](#-research-papers) · [Benchmarks & Datasets](#-benchmarks-and-datasets) · [Tools & Frameworks](#-tools-and-frameworks) · [Evaluation Metrics](#-evaluation-metrics) · [Open Challenges](#-open-challenges) · [Contributing](#-contributing)

</div>

---

## 📚 Table of Contents

- [✨ Overview](#-overview)
- [📖 Surveys and Tutorials](#-surveys-and-tutorials)
  - [Surveys](#surveys)
  - [Tutorials and Guides](#tutorials-and-guides)
- [📝 Research Papers](#-research-papers)
  - [🔎 Multimodal Retrieval and Embeddings](#-multimodal-retrieval-and-embeddings)
  - [🧠 General, Graph, and Agentic Multimodal RAG](#-general-graph-and-agentic-multimodal-rag)
  - [📄 Multimodal Document RAG](#-multimodal-document-rag)
  - [🎬 Video and Audio Multimodal RAG](#-video-and-audio-multimodal-rag)
  - [🏥 Domain-Specific Multimodal RAG](#-domain-specific-multimodal-rag)
- [📊 Benchmarks and Datasets](#-benchmarks-and-datasets)
  - [Benchmark Overview](#benchmark-overview)
  - [Document Retrieval and Long-Document Benchmarks](#document-retrieval-and-long-document-benchmarks)
  - [General, Cross-Modal, Graph, and Speech Benchmarks](#general-cross-modal-graph-and-speech-benchmarks)
- [🔧 Tools and Frameworks](#-tools-and-frameworks)
  - [End-to-End Multimodal RAG Frameworks](#end-to-end-multimodal-rag-frameworks)
  - [Visual Retrieval and Vector Search Engines](#visual-retrieval-and-vector-search-engines)
  - [Document Parsing and Layout Ingestion](#document-parsing-and-layout-ingestion)
  - [Evaluation Toolkits](#evaluation-toolkits)
- [📈 Evaluation Metrics](#-evaluation-metrics)
- [🚀 Open Challenges](#-open-challenges)
- [🤝 Contributing](#-contributing)
- [🙏 Acknowledgments](#-acknowledgments)
- [📄 License](#-license)

---

## ✨ Overview

**Multimodal Retrieval-Augmented Generation (Multimodal RAG)** equips Vision-Language Models (VLMs) and omni-modal foundation models with external retrieval across heterogeneous modalities—including **text, images, visually rich documents (PDFs, tables, charts, layouts), videos, audio, and knowledge graphs**. Compared with text-only RAG, Multimodal RAG preserves visual semantics, mitigates cross-modal hallucinations, and scales reasoning beyond fixed context windows.

```mermaid
flowchart LR
    A["Multimodal Sources<br/>(PDFs, Images, Video, Audio, KGs)"] --> B["Ingestion & Indexing<br/>(Layout Parsing / Page Screenshots / VLM Embeddings)"]
    B --> C["Multimodal Retrieval & Reranking<br/>(Dense, Late-Interaction, Hybrid, Graph)"]
    C --> D["Agentic Reasoning & Fusion<br/>(Iterative Search, Crop/Zoom, Reflection)"]
    D --> E["Grounded Generation & Evaluation<br/>(VLMs, Visual Citations, Faithfulness)"]
```

> **Conventions:** Entries within each section are ordered **reverse-chronologically** (`YYYY-MM`, newest first) based on arXiv submission or official release date. Want to add a paper, benchmark, or tool? Please check [CONTRIBUTING.md](CONTRIBUTING.md).

---

## 📖 Surveys and Tutorials

### Surveys

- **[Scaling Beyond Context: A Survey of Multimodal Retrieval-Augmented Generation for Document Understanding](https://arxiv.org/abs/2510.15253)** *(ACL 2026 · 2025-10)* [[Code](https://github.com/SensenGao/Multimodal-RAG-Survey-For-Document)] [[Project](https://sensengao.github.io/Multimodal-RAG-Survey/)] — Comprehensive survey of Multimodal RAG for visually rich documents, comparing OCR-based vs. vision-native pipelines, retrieval granularities, graph/agentic architectures, and cross-modal security risks.
- **[A Survey of Multimodal Retrieval-Augmented Generation](https://arxiv.org/abs/2504.08748)** *(arXiv · 2025-04)* — Systematic review of Multimodal RAG indexing, retrieval, fusion, and generation mechanisms aimed at grounding MLLMs and reducing hallucination.
- **[Ask in Any Modality: A Comprehensive Survey on Multimodal Retrieval-Augmented Generation](https://arxiv.org/abs/2502.08826)** *(ACL 2025 Findings · 2025-02)* [[ACL](https://aclanthology.org/2025.findings-acl.861/)] [[Code](https://github.com/llm-lab-org/Multimodal-RAG-Survey)] [[Project](https://multimodalrag.github.io/)] — Establishes a structured taxonomy across text-, vision-, video-, and audio-centric RAG pipelines, reranking/fusion strategies, agentic retrieval, robustness, and benchmarks.
- **[Retrieving Multimodal Information for Augmented Generation: A Survey](https://arxiv.org/abs/2303.10868)** *(EMNLP 2023 Findings · 2023-03)* — Early foundational survey reviewing methods and challenges in retrieving images, audio, video, and structured multimodal knowledge to augment generative models.

### Tutorials and Guides

- **[Multimodal Retrieval-Augmented Generation (RAG) with Document Retrieval (ColPali) and VLMs](https://huggingface.co/learn/cookbook/multimodal_rag_using_document_retrieval_and_vlms)** *(Hugging Face Cookbook)* — Hands-on tutorial demonstrating OCR-free PDF indexing with ColPali/Byaldi paired with Vision-Language Models for visual document QA.
- **[A Comprehensive Guide to Building Multimodal RAG Systems](https://www.analyticsvidhya.com/blog/2024/09/guide-to-building-multimodal-rag-systems/)** *(Analytics Vidhya · 2024-09)* — Step-by-step engineering guide covering multimodal chunking, cross-modal embeddings, and vector store integration.
- **[Multimodal RAG for PDFs with Text, Images, and Charts](https://pathway.com/developers/templates/multimodal-rag)** *(Pathway · 2024-06)* — Production template for real-time multimodal PDF ingestion and RAG over documents containing mixed text, tables, and charts.

---

## 📝 Research Papers

### 🔎 Multimodal Retrieval and Embeddings

- **[Qwen3-VL-Embedding and Qwen3-VL-Reranker: A Unified Framework for State-of-the-Art Multimodal Retrieval and Ranking](https://arxiv.org/abs/2601.04720)** *(arXiv · 2026-01)* [[Code](https://github.com/QwenLM/Qwen3-VL-Embedding)] [[Models](https://huggingface.co/collections/Qwen/qwen3-vl-embedding)] — Unified Qwen3-VL embedding and reranking family handling text, images, screenshots, and video across 30+ languages with Matryoshka representations and quantization support.
- **[VLM2Vec-V2: Advancing Multimodal Embedding for Videos, Images, and Visual Documents](https://arxiv.org/abs/2507.04590)** *(TMLR 2026 · 2025-07)* [[Code](https://github.com/TIGER-AI-Lab/VLM2Vec)] [[Dataset](https://huggingface.co/datasets/TIGER-Lab/MMEB-V2)] — Extends instruction-guided VLM embeddings to handle videos, visual documents, and temporal grounding under a unified contrastive framework.
- **[jina-embeddings-v4: Universal Embeddings for Multimodal Multilingual Retrieval](https://arxiv.org/abs/2506.18902)** *(arXiv · 2025-06)* [[Model](https://huggingface.co/jinaai/jina-embeddings-v4)] — 3.8B VLM-based multilingual multimodal embedding model with task-specific LoRA adapters supporting both single-vector dense and late-interaction multi-vector retrieval.
- **[GME: Improving Universal Multimodal Retrieval by Multimodal LLMs](https://arxiv.org/abs/2412.16855)** *(CVPR 2025 · 2024-12)* [[Model](https://huggingface.co/Alibaba-NLP/gme-Qwen2-VL-2B-Instruct)] — Universal multimodal embedding framework trained on 8M instances to support single-modal, cross-modal, fused-modal, and visual document retrieval.
- **[MegaPairs: Massive Data Synthesis for Universal Multimodal Retrieval](https://arxiv.org/abs/2412.14475)** *(ACL 2025 · 2024-12)* [[Code](https://github.com/FlagOpen/FlagEmbedding)] — Large-scale synthetic multimodal pair generation pipeline powering the BGE-VL series of general-purpose multimodal retrievers.
- **[MM-Embed: Universal Multimodal Retrieval with Multimodal LLMs](https://arxiv.org/abs/2411.02571)** *(ICLR 2025 · 2024-11)* [[Model](https://huggingface.co/nvidia/MM-Embed)] — Universal MLLM retriever introducing modality-aware hard negative mining to mitigate modality bias across text-centric and cross-modal retrieval tasks.
- **[VLM2Vec: Training Vision-Language Models for Massive Multimodal Embedding Tasks](https://arxiv.org/abs/2410.05160)** *(ICLR 2025 · 2024-10)* [[Code](https://github.com/TIGER-AI-Lab/VLM2Vec)] [[Dataset](https://huggingface.co/datasets/TIGER-Lab/MMEB-eval)] — Contrastive instruction-tuning framework adapting VLMs into universal multimodal embedders, introduced alongside the MMEB benchmark.
- **[E5-V: Universal Embeddings with Multimodal Large Language Models](https://arxiv.org/abs/2407.12580)** *(arXiv · 2024-07)* [[Code](https://github.com/kongds/E5-V)] — Adapts MLLMs into universal multimodal embeddings via prompt-guided single-modality (text-only) contrastive training, bridging the modality gap at low training cost.
- **[ColPali: Efficient Document Retrieval with Vision Language Models](https://arxiv.org/abs/2407.01449)** *(ICLR 2025 · 2024-07)* [[Code](https://github.com/illuin-tech/colpali)] [[Hub](https://huggingface.co/vidore)] — Introduces late-interaction multi-vector document retrieval over raw page images using VLMs, bypassing OCR and layout parsing bottlenecks.
- **[DSE: Unifying Multimodal Retrieval via Document Screenshot Embedding](https://arxiv.org/abs/2406.11251)** *(EMNLP 2024 · 2024-06)* — Directly encodes document screenshots into dense visual embeddings with VLMs for unified, parsing-free multimodal document retrieval.
- **[UniIR: Training and Benchmarking Universal Multimodal Information Retrievers](https://arxiv.org/abs/2311.17136)** *(ECCV 2024 · 2023-11)* [[Code](https://github.com/TIGER-AI-Lab/UniIR)] — Foundational instruction-guided universal multimodal retriever trained across heterogeneous retrieval tasks on the M-BEIR benchmark.

### 🧠 General, Graph, and Agentic Multimodal RAG

- **[MMGraph-Agent: Agentic Multimodal RAG via Cache-Inspired Multimodal Knowledge HyperGraphs](https://arxiv.org/abs/2611.10657)** *(NeurIPS 2026 · 2026-11)* — Agentic multimodal RAG framework organizing visual and textual knowledge into cache-inspired multimodal hypergraphs for multi-hop reasoning.
- **[CLIMB: Confidence-Guided Complementary Evidence for Multimodal Retrieval-Augmented Generation](https://arxiv.org/abs/2610.03421)** *(EMNLP 2026 Findings · 2026-10)* — Dynamically monitors model confidence to retrieve complementary cross-modal evidence only when uncertainty warrants additional grounding.
- **[MG²-RAG: Multi-Granularity Graph for Multimodal Retrieval-Augmented Generation](https://arxiv.org/abs/2604.04969)** *(ECCV 2026 · 2026-04)* [[Code](https://github.com/Daboolu/MG2-RAG)] [[Project](https://daboolu.github.io/MG2-RAG/)] — Retrieves visual and textual evidence across multiple granularities using a hierarchical multimodal graph.
- **[VimRAG: Navigating Massive Visual Context in Retrieval-Augmented Generation via Multimodal Memory Graph](https://arxiv.org/abs/2602.12735)** *(ICML 2026 · 2026-02)* [[Code](https://github.com/Alibaba-NLP/VRAG)] — Replaces linear agentic interaction histories with a structured multimodal memory graph to navigate massive visual contexts efficiently.
- **[RAG-Anything: All-in-One RAG Framework](https://arxiv.org/abs/2510.12323)** *(arXiv · 2025-10)* [[Code](https://github.com/HKUDS/RAG-Anything)] — Unified multimodal RAG architecture building dual cross-modal knowledge graphs across text, images, structured tables, and mathematical equations.
- **[MMSearch-R1: Incentivizing LMMs to Search](https://arxiv.org/abs/2506.20670)** *(ACL 2026 · 2025-06)* [[Code](https://github.com/EvolvingLMMs-Lab/multimodal-search-r1)] — End-to-end reinforcement learning framework training LMMs to perform on-demand, multi-turn image and text searches while avoiding redundant retrieval calls.
- **[VRAG-RL: Empower Vision-Perception-Based RAG for Visually Rich Information Understanding via Iterative Reasoning with Reinforcement Learning](https://arxiv.org/abs/2505.22019)** *(NeurIPS 2025 · 2025-05)* [[Code](https://github.com/Alibaba-NLP/VRAG)] — Trains VLMs with reinforcement learning over a custom visual-perception action space (cropping, scaling, re-querying) for coarse-to-fine multimodal RAG.
- **[HM-RAG: Hierarchical Multi-Agent Multimodal Retrieval Augmented Generation](https://arxiv.org/abs/2504.12330)** *(ACM MM 2025 · 2025-04)* [[Code](https://github.com/ocean-luna/HMRAG)] — Three-tier hierarchical multi-agent system coordinating query decomposition, parallel vector/graph/web retrieval, and consensus-based answer synthesis.
- **[Progressive Multimodal Reasoning via Active Retrieval](https://arxiv.org/abs/2412.14835)** *(ACL 2025 · 2024-12)* — Proposes a progressive reasoning framework that triggers active multimodal retrieval steps iteratively to solve complex multi-hop visual tasks.
- **[ReflectiVA: Augmenting Multimodal LLMs with Self-Reflective Tokens for Knowledge-based Visual Question Answering](https://arxiv.org/abs/2411.16863)** *(CVPR 2025 · 2024-11)* [[Code](https://github.com/aimagelab/ReflectiVA)] — Extends MLLMs with self-reflective tokens to dynamically decide when external knowledge is needed and verify retrieved evidence relevance.
- **[EchoSight: Advancing Visual-Language Models with Wiki Knowledge](https://arxiv.org/abs/2407.12735)** *(EMNLP 2024 Findings · 2024-07)* [[Code](https://github.com/Go2Heart/EchoSight)] [[Project](https://go2heart.github.io/echosight)] — Two-stage knowledge-based VQA pipeline combining visual-only search with multimodal reranking to retrieve fine-grained encyclopedic Wikipedia sections.

### 📄 Multimodal Document RAG

- **[RouteDRAG: Learning to Route and Control Agentic Execution for Multimodal Document RAG](https://arxiv.org/abs/2610.36444)** *(arXiv · 2026-10)* [[Code](https://github.com/Ereshkigal1/RouteDRAG)] — Learns adaptive routing policies to balance lightweight retrieval and multi-step agentic execution in multimodal document RAG.
- **[VisRAG 2.0 (EvisRAG): Mitigating Visual Hallucinations via Evidence-Guided Multi-Image Reasoning in Visual Retrieval-Augmented Generation](https://arxiv.org/abs/2510.09733)** *(ACM MM 2026 · 2025-10)* [[Code](https://github.com/OpenBMB/VisRAG)] — Reduces visual hallucinations in multi-page Visual RAG via evidence-guided multi-image reasoning.
- **[SimpleDoc: Multi-Modal Document Understanding with Dual-Cue Page Retrieval and Iterative Refinement](https://arxiv.org/abs/2506.14035)** *(EMNLP 2025 · 2025-06)* [[Code](https://github.com/ag2ai/SimpleDoc)] — Lightweight document RAG pipeline pairing dual-cue page retrieval (visual embeddings + page summaries) with an iterative VLM refinement loop.
- **[MDocAgent: A Multi-Modal Multi-Agent Framework for Document Understanding](https://arxiv.org/abs/2503.13964)** *(arXiv · 2025-03)* [[Code](https://github.com/aiming-lab/MDocAgent)] — Coordinates five specialized agents (general, critical, text, image, and summarizing) over jointly retrieved text and visual document contexts.
- **[ViDoRAG: Visual Document Retrieval-Augmented Generation via Dynamic Iterative Reasoning Agents](https://arxiv.org/abs/2502.18017)** *(EMNLP 2025 · 2025-02)* [[Code](https://github.com/Alibaba-NLP/ViDoRAG)] [[Dataset](https://huggingface.co/datasets/autumncc/ViDoSeek)] — Combines GMM-based hybrid visual-textual retrieval with an actor-critic multi-agent iterative workflow, accompanied by the ViDoSeek benchmark.
- **[VisDoM: Multi-Document QA with Visually Rich Elements Using Multimodal Retrieval-Augmented Generation](https://arxiv.org/abs/2412.10704)** *(NAACL 2025 · 2024-12)* — Fuses visual and textual RAG pipelines for multi-document QA across charts, tables, and slides, introducing VisDoMBench.
- **[VisRAG: Vision-based Retrieval-augmented Generation on Multi-modality Documents](https://arxiv.org/abs/2410.10594)** *(ICLR 2025 · 2024-10)* [[Code](https://github.com/OpenBMB/VisRAG)] — End-to-end vision-based RAG pipeline retrieving and reasoning directly over document page images via VLMs to avoid OCR information loss.
- **[Unified Multimodal Interleaved Document Representation for Retrieval](https://arxiv.org/abs/2410.02729)** *(EACL 2026 Findings · 2024-10)* — Learns unified dense representations over documents with interleaved text and images for multimodal information retrieval.

### 🎬 Video and Audio Multimodal RAG

- **[MemoryCard: Topic-Aware Multi-Modal Clue Compression for Long-Video Question Answering](https://aclanthology.org/2026.emnlp-main.553/)** *(EMNLP 2026 · 2026-10)* [[arXiv](https://arxiv.org/abs/2606.05917)] [[Code](https://github.com/NEUIR/MemoryCard)] [[Project](https://neuir.github.io/MemoryCard/)] — Training-free, question-agnostic video-memory RAG framework compressing long videos into event-level multimodal Memory Cards (burning topic gists, temporal spans, and aligned ASR onto keyframes) and retrieving 44 multi-resolution cards in temporal order for frozen VLMs.
- **[AudioRAG+: Feedback-driven Retrieval-augmented Audio Generation with Large Audio Language Models](https://arxiv.org/abs/2511.01091)** *(ICASSP 2026 · 2025-11)* — Uses Large Audio Language Models in a feedback-driven retrieval loop to recover missing sound events in text-to-audio generation.
- **[WavRAG: Audio-Integrated Retrieval Augmented Generation for Spoken Dialogue Models](https://arxiv.org/abs/2502.14727)** *(ACL 2025 · 2025-02)* — Native end-to-end audio RAG for spoken dialogue models that retrieves directly over raw audio and text without cascading ASR transcription errors.
- **[VideoRAG: Retrieval-Augmented Generation with Extreme Long-Context Videos](https://arxiv.org/abs/2502.01549)** *(KDD 2026 · 2025-02)* [[Code](https://github.com/HKUDS/VideoRAG)] — Dual-channel architecture combining graph-based textual knowledge grounding and multimodal visual context encoding to enable RAG over hours-long videos.
- **[Video-RAG: Visually-aligned Retrieval-Augmented Long Video Comprehension](https://arxiv.org/abs/2411.13093)** *(NeurIPS 2025 · 2024-11)* [[Code](https://github.com/Leon1207/Video-RAG-master)] [[Project](https://video-rag.github.io/)] — Training-free framework extracting visually aligned auxiliary cues (ASR, OCR, object detection) to enhance LVLMs on long-video QA.

### 🏥 Domain-Specific Multimodal RAG

- **[MERGE: Knowledge Completes the Vision: A Multimodal Entity-aware Retrieval-Augmented Generation Framework for News Image Captioning](https://arxiv.org/abs/2511.21002)** *(AAAI 2026 Oral · 2025-11)* [[Code](https://github.com/youxiaoxing/MERGE)] — Retrieves entity-specific multimodal context to ground news image captions accurately in named entities and real-world events.
- **[AlzheimerRAG: Multimodal Retrieval Augmented Generation for Clinical Use Cases using PubMed Articles](https://arxiv.org/abs/2412.16701)** *(MAKE 2025 · 2024-12)* — Biomedical multimodal RAG pipeline indexing PubMed articles and figures for Alzheimer's disease research and clinical QA.
- **[MMed-RAG: Versatile Multimodal RAG System for Medical Vision Language Models](https://arxiv.org/abs/2410.13085)** *(ICLR 2025 · 2024-10)* [[Code](https://github.com/richard-peng-xia/MMed-RAG)] — Medical multimodal RAG system featuring domain-aware retrieval, adaptive context selection, and preference fine-tuning across radiology, pathology, and ophthalmology.
- **[RULE: Reliable Multimodal RAG for Factuality in Medical Vision Language Models](https://arxiv.org/abs/2407.05131)** *(EMNLP 2024 · 2024-07)* [[Code](https://github.com/richard-peng-xia/RULE)] — Controls retrieval risk via calibrated context-count selection and knowledge-balanced DPO to prevent medical VLM hallucinations and over-reliance on noisy context.

---

## 📊 Benchmarks and Datasets

### Benchmark Overview

| Benchmark | Venue / Year | Modalities | Primary Focus |
| :--- | :--- | :--- | :--- |
| **[AICC Bench](https://arxiv.org/abs/2612.30293)** | arXiv 2026 | Speech + Text | Full-duplex spoken retrieval timing & latency-sensitive QA |
| **[OmniDocStructBench](https://github.com/omnidocai/OmniDocStructBench)** | Release 2026 | Multilingual PDF / Image | Document layout detection & reading order (incl. WikiStruct v0) |
| **[VisR-RAG-Fin](https://arxiv.org/abs/2610.24822)** | SIGIR-AP 2026 | PDF (Text, Tables, Charts) | Multimodal RAG over visually rich financial filings |
| **[MKG-RAG-Bench](https://arxiv.org/abs/2606.26458)** | KDD 2026 | Text + Image + KG | Retrieval evaluation for Multimodal Knowledge Graph RAG |
| **[MMEB-V3](https://arxiv.org/abs/2604.23321)** | COLM 2026 | Image, Video, Doc, Audio | Omni-modality embedding & retrieval evaluation |
| **[ViDoRe V3](https://arxiv.org/abs/2601.08620)** | ACL 2026 | Multilingual Visual Docs | End-to-end RAG, bounding-box grounding & multi-type queries |
| **[UNIDOC-BENCH](https://arxiv.org/abs/2510.03663)** | EMNLP 2026 Findings | Multi-page Visual Docs | Unified document-centric Multimodal RAG evaluation |
| **[MMESGBench](https://arxiv.org/abs/2507.18932)** | ACM MM 2025 | Long ESG PDFs | Single/cross-page & unanswerable multimodal ESG reasoning |
| **[RAVENEA](https://arxiv.org/abs/2505.14462)** | ICLR 2026 | Image + Text | Retrieval-augmented visual culture understanding |
| **[REAL-MM-RAG](https://arxiv.org/abs/2502.12342)** | ACL 2025 | Visual Docs & Tables | Real-world queries & query-rephrasing retrieval robustness |
| **[MRAMG-Bench](https://arxiv.org/abs/2502.04176)** | SIGIR 2025 | Image + Text (I/O) | Multimodal retrieval-augmented *multimodal* generation |
| **[MMDocIR](https://arxiv.org/abs/2501.08828)** | EMNLP 2025 | Long PDFs | Page-level and fine-grained layout-level document retrieval |
| **[LongDocURL](https://arxiv.org/abs/2412.18424)** | ACL 2025 | 33K+ PDF Pages | Long-document understanding, numerical reasoning & locating |
| **[OmniDocBench](https://arxiv.org/abs/2412.07626)** | CVPR 2025 | Diverse PDFs | Comprehensive PDF parsing & layout extraction benchmark |
| **[M-Longdoc](https://arxiv.org/abs/2411.06176)** | EMNLP 2025 | Super-long PDFs (200+ pp.) | Super-long multimodal document QA & retrieval-aware tuning |
| **[M3DocVQA / M3DocRAG](https://arxiv.org/abs/2411.04952)** | arXiv 2024 | 3K+ PDFs / 40K+ Pages | Open-domain multi-page, multi-document visual QA |
| **[MRAG-Bench](https://arxiv.org/abs/2410.08182)** | ICLR 2025 | Image + Text | Vision-centric RAG isolating visual-over-text retrieval gains |
| **[MMLongBench-Doc](https://arxiv.org/abs/2407.01523)** | NeurIPS 2024 Spotlight | 135 Long PDFs | Cross-page visual document QA & unanswerable detection |
| **[SPIQA](https://arxiv.org/abs/2407.09413)** | NeurIPS 2024 | 25K Scientific Papers | 270K QA pairs over scientific figures and tables |

### Document Retrieval and Long-Document Benchmarks

- **[OmniDocStructBench & WikiStruct v0](https://github.com/omnidocai/OmniDocStructBench)** *(Release · 2026-12)* [[Leaderboard](https://omnidocai.github.io/OmniDocStructBench/)] — Apache-2.0 document layout detection benchmark (DocLayNet, OmniDocBench, ICDAR-2023) plus the CC BY-SA 4.0 WikiStruct v0 dataset (415 Wikipedia-typeset pages across 10 languages including RTL Arabic, with clean, scan, and photo copies).
- **[VisR-RAG-Fin: Benchmarking Multimodal RAG over Visually Rich Financial Documents](https://arxiv.org/abs/2610.24822)** *(SIGIR-AP 2026 · 2026-10)* — Evaluates multimodal retrieval and generation over visually rich financial filings with dense tables and charts.
- **[ViDoRe V3: A Comprehensive Evaluation of Retrieval Augmented Generation in Complex Real-World Scenarios](https://arxiv.org/abs/2601.08620)** *(ACL 2026 · 2026-01)* [[Hub](https://huggingface.co/vidore)] — Comprehensive multilingual visual document RAG benchmark combining retrieval relevance, bounding-box localization, and human-verified answers across professional domains.
- **[UNIDOC-BENCH: A Unified Benchmark for Document-Centric Multimodal RAG](https://arxiv.org/abs/2510.03663)** *(EMNLP 2026 Findings · 2025-10)* — Unified end-to-end benchmark comparing text-based, vision-based, and hybrid multimodal RAG pipelines on document-centric QA.
- **[MMESGBench: Pioneering Multimodal Understanding and Complex Reasoning Benchmark for ESG Tasks](https://arxiv.org/abs/2507.18932)** *(ACM MM 2025 · 2025-07)* [[Code](https://github.com/Zhanglei1103/MMESGBench)] — 933 expert-validated QA pairs over 45 long multimodal ESG reports (text, tables, charts, layout) covering single-page, cross-page, and unanswerable questions with fine-grained evidence.
- **[FinRAGBench-V: A Benchmark for Multimodal RAG with Visual Citation in the Financial Domain](https://arxiv.org/abs/2505.17471)** *(arXiv · 2025-05)* — Evaluates financial multimodal RAG systems with fine-grained visual citation grounding across bilingual corporate reports.
- **[ViDoRe Benchmark V2: Raising the Bar for Visual Retrieval](https://arxiv.org/abs/2505.17166)** *(arXiv · 2025-05)* [[Code](https://github.com/illuin-tech/vidore-benchmark)] [[Hub](https://huggingface.co/vidore)] — Addresses ViDoRe V1 saturation with blind contextual queries, cross-document retrieval, and multi-language visual document tasks.
- **[Benchmarking Retrieval-Augmented Multimodal Generation for Document Question Answering](https://arxiv.org/abs/2505.16470)** *(NeurIPS 2025 D&B · 2025-05)* — Systematic NeurIPS D&B benchmark studying retriever-generator interactions in multimodal document QA.
- **[REAL-MM-RAG: A Real-World Multi-Modal Retrieval Benchmark](https://arxiv.org/abs/2502.12342)** *(ACL 2025 · 2025-02)* — Realistic multi-modal document retrieval benchmark emphasizing table-heavy documents and query-rephrasing robustness beyond keyword matching.
- **[MMDocIR: Benchmarking Multimodal Retrieval for Long Documents](https://arxiv.org/abs/2501.08828)** *(EMNLP 2025 · 2025-01)* — Benchmarks both page-level and fine-grained layout-level retrieval to localize exact evidence elements inside long documents.
- **[LongDocURL: A Comprehensive Multimodal Long Document Benchmark Integrating Understanding, Reasoning, and Locating](https://arxiv.org/abs/2412.18424)** *(ACL 2025 · 2024-12)* [[Code](https://github.com/dengc2023/LongDocURL)] [[Dataset](https://huggingface.co/datasets/dengchao/LongDocURL)] — 2,325 QA pairs across 20 sub-tasks and 33,000+ document pages testing long-document understanding, numerical reasoning, and cross-element locating.
- **[OmniDocBench: Benchmarking Diverse PDF Document Parsing with Comprehensive Annotations](https://arxiv.org/abs/2412.07626)** *(CVPR 2025 · 2024-12)* [[Code](https://github.com/opendatalab/OmniDocBench)] — Comprehensive evaluation benchmark for PDF document parsing, layout analysis, tables, formulas, and reading order upstream of Document RAG.
- **[Document Haystacks: Vision-Language Reasoning Over Piles of 1000+ Documents](https://arxiv.org/abs/2411.16740)** *(CVPR 2025 · 2024-11)* — Needle-in-a-haystack multimodal RAG benchmark derived from DocVQA and InfographicVQA with 300 evaluation and 3,000 training questions over 1,000+ documents.
- **[M-Longdoc: A Benchmark for Multimodal Super-Long Document Understanding and a Retrieval-Aware Tuning Framework](https://arxiv.org/abs/2411.06176)** *(EMNLP 2025 · 2024-11)* — 851 open-ended QA samples over super-long (200+ page) academic papers, technical manuals, and financial reports, paired with a retrieval-aware tuning framework.
- **[M3DocRAG: Multi-modal Retrieval is What You Need for Multi-page Multi-document Understanding](https://arxiv.org/abs/2411.04952)** *(arXiv · 2024-11)* [[Project](https://m3docrag.github.io)] — Introduces M3DocVQA for open-domain visual DocVQA over 3,000+ PDFs (40,000+ pages) alongside a ColPali-based multi-document RAG framework.
- **[SPIQA: A Dataset for Multimodal Question Answering on Scientific Papers](https://arxiv.org/abs/2407.09413)** *(NeurIPS 2024 D&B · 2024-07)* [[Code](https://github.com/google/spiqa)] — Large-scale scientific QA benchmark (270K questions across 25K papers) focused on interpreting complex figures and tables in research articles.
- **[MMLongBench-Doc: Benchmarking Long-Context Document Understanding with Visualizations](https://arxiv.org/abs/2407.01523)** *(NeurIPS 2024 Spotlight · 2024-07)* [[Dataset](https://huggingface.co/datasets/yubo2333/MMLongBench-Doc)] — 1,082 expert-annotated questions over 135 lengthy PDFs (avg. 47.5 pages), featuring 33.7% cross-page queries and 20.6% unanswerable questions for hallucination testing.

### General, Cross-Modal, Graph, and Speech Benchmarks

- **[AICC Bench: Do Full-Duplex Assistants Search When Needed and Deliver Correct Answers in Time?](https://arxiv.org/abs/2612.30293)** *(arXiv · 2026-12)* [[Dataset](https://huggingface.co/datasets/sungguk/aicc-bench)] — 932 held-out spoken follow-up queries paired with web and software documentation text evidence, evaluating retrieval triggering and timely spoken answer delivery.
- **[MKG-RAG-Bench: Benchmarking Retrieval in Multimodal Knowledge Graph-Augmented Generation](https://arxiv.org/abs/2606.26458)** *(KDD 2026 · 2026-06)* — Benchmarks retrieval accuracy and multi-hop reasoning over multimodal knowledge graphs combining visual entities and relational triples.
- **[MMEB-V3: Measuring the Performance Gaps of Omni-Modality Embedding Models](https://arxiv.org/abs/2604.23321)** *(COLM 2026 · 2026-04)* [[Code](https://github.com/TIGER-AI-Lab/VLM2Vec)] — Omni-modality embedding benchmark extending MMEB/MMEB-V2 to systematically measure cross-modal retrieval gaps across images, video, documents, and audio.
- **[RAVENEA: A Benchmark for Multimodal Retrieval-Augmented Visual Culture Understanding](https://arxiv.org/abs/2505.14462)** *(ICLR 2026 · 2025-05)* [[Project](https://jiaangli.github.io/ravenea/)] — Evaluates whether multimodal retrieval strengthens MLLMs on culturally diverse, fine-grained visual understanding tasks.
- **[MRAMG-Bench: A Comprehensive Benchmark for Advancing Multimodal Retrieval-Augmented Multimodal Generation](https://arxiv.org/abs/2502.04176)** *(SIGIR 2025 · 2025-02)* — Benchmarks systems that retrieve multimodal context to generate interleaved multimodal (text + image) outputs.
- **[OmniSearch / Dyn-VQA: Benchmarking Multimodal Retrieval Augmented Generation with Dynamic VQA Dataset and Self-Adaptive Planning Agent](https://arxiv.org/abs/2411.02937)** *(ICLR 2025 · 2024-11)* — Evaluates dynamic, multi-hop, time-sensitive multimodal RAG via the Dyn-VQA dataset and a self-adaptive retrieval planning agent.
- **[MRAG-Bench: Vision-Centric Evaluation for Retrieval-Augmented Multimodal Models](https://arxiv.org/abs/2410.08182)** *(ICLR 2025 · 2024-10)* [[Dataset](https://huggingface.co/datasets/uclanlp/MRAG-Bench)] — Vision-centric benchmark specifically designed to isolate scenarios where retrieving visual evidence outperforms retrieving textual knowledge.

---

## 🔧 Tools and Frameworks

### End-to-End Multimodal RAG Frameworks

- **[RAG-Anything](https://github.com/HKUDS/RAG-Anything)** — All-in-one multimodal RAG framework supporting unified dual-graph indexing and retrieval over text, images, tables, and equations.
- **[Kiln](https://kiln.tech)** [[GitHub](https://github.com/Kiln-AI/Kiln)] — Open-source platform for building and evaluating production AI systems, featuring drag-and-drop multimodal RAG pipelines (text, image, audio, video), evaluations, agents, MCP tool-calling, synthetic data generation, and fine-tuning.
- **[Pixeltable](https://github.com/pixeltable/pixeltable)** — Declarative multimodal AI data engine supporting document, image, audio, and video chunking, automated embedding indexing, hybrid vector search, and incremental updates for Multimodal RAG.
- **[LlamaIndex](https://github.com/run-llama/llama_index)** — Comprehensive document and multimodal orchestration framework with native VLM retrievers, multi-vector indexes, and agentic RAG workflows.
- **[Haystack](https://github.com/deepset-ai/haystack)** — Modular open-source orchestration framework for building customizable multimodal retrieval, routing, memory, and agentic RAG pipelines.
- **[Pathway](https://github.com/pathwaycom/pathway)** — Real-time Python data-processing and streaming RAG engine supporting incremental multimodal document indexing.
- **[Together Cookbook](https://github.com/togethercomputer/together-cookbook)** — Curated collection of open-source notebooks and recipes for building RAG and multimodal AI applications.

### Visual Retrieval and Vector Search Engines

- **[ColPali Engine](https://github.com/illuin-tech/colpali)** — Official training and inference codebase for ColVision late-interaction visual document retrievers (`ColPali`, `ColQwen2`, `ColSmol`).
- **[Byaldi](https://github.com/AnswerDotAI/byaldi)** — Minimalist Python wrapper for indexing and searching PDFs with ColPali-style late-interaction multimodal models in a few lines of code.
- **[Qdrant](https://github.com/qdrant/qdrant)** — High-performance vector search engine with native multi-vector (ColBERT/ColPali) indexing and binary quantization for scalable visual document RAG.
- **[LanceDB](https://github.com/lancedb/lancedb)** — Developer-friendly embedded multimodal vector lakehouse storing raw media (images, video, documents) alongside embeddings.
- **[Vespa](https://github.com/vespa-engine/vespa)** — Production-scale AI search platform supporting hybrid lexical, dense, and multi-vector MaxSim ranking for ColPali/visual document retrieval.

### Document Parsing and Layout Ingestion

- **[PP-DocLayoutV4](https://github.com/omnidocai/PP-DocLayoutV4)** [[Paper](https://github.com/omnidocai/PP-DocLayoutV4/blob/main/paper/PP-DocLayoutV4-ONNX.pdf)] [[Model](https://huggingface.co/omnidoc/PP-DocLayoutV4)] [[Project](https://omnidoc.top/)] — Apache-2.0 25-class document layout analysis and reading-order engine with box-level parity across ONNX Runtime, OpenVINO, PaddlePaddle, and Rust (`1.32x` V100, `1.42x` Xeon ORT vs. PaddleX API) for multimodal PDF/document RAG ingestion.
- **[MinerU](https://github.com/opendatalab/MinerU)** — High-accuracy open-source document parser transforming complex PDFs, multi-column layouts, tables, and formulas into LLM/RAG-ready Markdown and JSON.
- **[Docling](https://github.com/docling-project/docling)** — IBM's open-source document conversion toolkit extracting structured layouts, reading order, tables, and images from PDFs and Office formats.
- **[Marker](https://github.com/datalab-to/marker)** — Fast PDF-to-Markdown/JSON converter with high-accuracy layout, equation, and table extraction.
- **[Unstructured](https://github.com/Unstructured-IO/unstructured)** — Open-source ETL library for partitioning, enriching, and chunking diverse multimodal documents for downstream RAG pipelines.

### Evaluation Toolkits

- **[ViDoRe Benchmark](https://github.com/illuin-tech/vidore-benchmark)** — Official evaluation suite and leaderboard tooling for benchmarking visual document retrieval models.
- **[Ragas](https://github.com/vibrantlabsai/ragas)** — Open-source evaluation toolkit for measuring retrieval recall/precision, faithfulness, and context relevance across RAG pipelines.

---

## 📈 Evaluation Metrics

| Dimension | Key Metrics | What It Measures |
| :--- | :--- | :--- |
| **Retrieval Quality** | `Recall@k`, `Precision@k`, `NDCG@k`, `MRR`, `mAP` | Ranking quality of retrieved pages, images, video clips, or audio segments |
| **Fine-Grained Grounding** | Page Hit Rate, Layout/BBox `IoU`, Visual Citation F1 | Whether the system localizes the exact region, chart, table, or frame supporting the answer |
| **Generation & Faithfulness** | VQA Accuracy, Exact Match, `ANLS`, `ROUGE`, `VLM-as-a-Judge`, Faithfulness | Answer correctness, visual grounding, and absence of cross-modal hallucinations |
| **Calibration & Safety** | Unanswerable F1 / Abstention Calibration, Attack Success Rate (ASR) | Reliability in declining unanswerable queries and resisting poisoned visual documents |
| **System Efficiency** | Index Size (bytes/page), Query Latency (p50/p95), Visual Token Budget | Practical scalability of multi-vector indices and iterative agentic retrieval |

---

## 🚀 Open Challenges

- **Multi-Vector Index Scaling & Storage Overhead:** Late-interaction visual retrievers (e.g., ColPali/ColQwen2) generate hundreds of patch vectors per page; binary quantization, token pooling, and hybrid text-visual routing remain critical for million-document scale.
- **Cross-Modal Grounding & Hallucination Control:** Balancing parametric VLM knowledge against noisy or conflicting retrieved visual evidence—and calibrating reliable abstention on unanswerable queries—remains unsolved.
- **Agentic Test-Time Compute vs. Latency:** Iterative search, crop-and-zoom, and RL-trained reasoning agents dramatically improve accuracy on dense documents, but incur high latency and token budgets in production.
- **Streaming Long-Video & Full-Duplex Audio RAG:** Compressing hours-long video streams and deciding *when* to retrieve during real-time spoken conversations demand low-latency memory structures.
- **Multimodal Security & Poisoning Defenses:** Image-only retrieval poisoning, adversarial layout injections, and datastore extraction create novel attack surfaces that text-only RAG guardrails cannot catch.

---

## 🤝 Contributing

Contributions are warmly welcome! Whether you want to add a new paper, benchmark, dataset, tool, or fix metadata/broken links:

1. Read [CONTRIBUTING.md](CONTRIBUTING.md) for entry formatting, categorization, and quality guidelines.
2. Open a [Pull Request](https://github.com/JarvisUSTC/Awesome-Multimodal-RAG/pulls) using the PR template, or suggest a resource via [GitHub Issues](https://github.com/JarvisUSTC/Awesome-Multimodal-RAG/issues/new/choose).

---

## 🙏 Acknowledgments

Thanks to all researchers, open-source maintainers, and community contributors advancing Multimodal RAG. If you find this repository helpful, please consider giving it a ⭐!

---

## 📄 License

This repository is licensed under the [MIT License](LICENSE).
