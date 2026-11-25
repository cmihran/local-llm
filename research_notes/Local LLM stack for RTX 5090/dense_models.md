# Dense open-weight LLMs (7B–40B) for a single RTX 5090 (32 GB) with 128k+ context: state as of 2026-11-25

Scope note: dense models only. MoE models are covered by another researcher and appear here only as brief reference points. Research date: 2026-11-25. Unless a line says "independent", benchmark numbers are **vendor-reported**. KV figures are bf16 unless stated. 1 GiB = 1024 MiB.

---

## Q1. Which dense open-weight models were released or updated June–Nov 2026, and which are top-tier for coding/agentic use?

### Takeaway
Three dense models released between June and November 2026 lead for local agentic coding on 32 GB: **Qwen3.8-27B** (Aug 2026), **Nanbeige4.3-33B** (Oct 24, 2026), and **K2 Horizon 32B** (Sep 2026). Two more are worth a look, **Meta Muse Glimmer 30B** (Aug 10, 2026) and the older **Gemma 4 31B** (Apr 2, 2026). Nanbeige4.3-33B is the only one with independent evidence that it beats Qwen3.8-27B on agentic terminal work. It also has a 3x heavier KV cache, which makes 128k on 32 GB tight. No Qwen4 open weights, Devstral, Mistral Small, Phi, Granite 5, OLMo or Nemotron dense release in the 7B–40B range turned up for Jun–Nov 2026.

### Cited Findings

**Release timeline (dense, 7B–40B)**
- **Gemma 4 31B** (Google): 30.7B dense, released 2026-04-02, Apache-2.0, 262,144 context. It mixes sliding-window and global attention at 5:1 with GQA and QK-Norm. **Gemma 4 12B** followed on 2026-06-03 with the same attention recipe and 262k context. — [Raschka LLM Architecture Gallery](https://sebastianraschka.com/llm-architecture-gallery/)
- **Qwen3.6-27B** (Alibaba): released 2026-04-22, Apache-2.0, 262,144 native (1.01M with YaRN). It uses a 3:1 Gated DeltaNet : gated-attention hybrid. — [Raschka gallery](https://sebastianraschka.com/llm-architecture-gallery/)
- **Granite 4.1 30B** (IBM): released 2026-04-29, Apache-2.0, plain GQA, 131,072 context, 256 KiB/token KV. — [Raschka gallery](https://sebastianraschka.com/llm-architecture-gallery/). IBM **Granite 4.2 30B** shows up only as a comparison row in K2 Horizon's table (TB 2.1 = 26.6, GPQA = 64.4), so it is not competitive. — [IFM/K2-Horizon-32B HF card](https://huggingface.co/IFM/K2-Horizon-32B)
- **BTL-3 (27B)**: released 2026-07-20. It is a Qwen3.8-architecture 27B base plus a 934 MB LoRA adapter, Apache-2.0. — [Raschka gallery](https://sebastianraschka.com/llm-architecture-gallery/)
- **Meta Muse Glimmer 30B**: released 2026-08-10 (OpenRouter lists 08-09). It is Apache-2.0 and Meta's first open-weights release since Llama 4. It is dense and multimodal, distilled from the closed Muse Spark, and built for agents on a single consumer GPU. Weights are about 60 GB BF16 and about 18 GB at 4-bit. Context is 128k/131k. — [VentureBeat](https://venturebeat.com/ai/meta-returns-to-open-source-with-muse-glimmer-an-apache-2-0-licensed-30b-parameter-ai-model-optimized-for-agents-available-now/); [Phoronix](https://www.phoronix.com/news/Meta-Muse-Glimmer); [Raschka Muse Glimmer notes, 2026-08-11](https://www.sebastianraschka.com/blog/2026/muse-glimmer-30b-architecture-notes.html)
- **Qwen3.8-27B** (Alibaba): Apache-2.0. The HF citation says "August 2026", the collection was updated Aug 13, and Wikipedia/Raschka give 2026-08-14 (morphllm says Aug 5, which conflicts). It is 64 layers: 16 × (3 × Gated DeltaNet + 1 × Gated Attention). Gated attention has 24 Q and 4 KV heads with head dim 256. It has MTP, a vision encoder, and 262,144 native context (1M with YaRN ×4). — [Qwen/Qwen3.8-27B HF card](https://huggingface.co/Qwen/Qwen3.8-27B); [Wikipedia: Qwen](https://en.wikipedia.org/wiki/Qwen)
- **K2 Horizon 32B** (MBZUAI Institute of Foundation Models): released 2026-09-03, Apache-2.0, dense 32B (safetensors metadata says 35B), native 524,288 context. It is part of a six-model fleet (375B-A23B, 36B-A4B, 32B, 7B, 3.7B, 0.9B). The tech report was still pending at the card's last update (2026-09-28). — [llm-stats](https://llm-stats.com/models/k2-horizon-32b); [IFM/K2-Horizon-32B HF card](https://huggingface.co/IFM/K2-Horizon-32B); [IFM blog](https://ifm.ai/blog/k2/)
- **Ternary Bonsai 2 27B** (PrismML): ternary Qwen3.8-27B derivative, released 2026-09-17/18, Apache-2.0 (details in Q6). — [PR Newswire via Morningstar](https://www.morningstar.com/news/pr-newswire/20260917sf50707/prismml-launches-bonsai-2-27b-its-most-capable-model-yet)
- **Nanbeige4.3-33B** (Nanbeige LLM Lab / BOSS Zhipin): weights published 2026-10-24, Apache-2.0, 512K (524,288) context. It is a dense Llama-class model: 52 layers, hidden 7168, 56 Q / 8 KV heads, head dim 128, about 66 GB BF16. The card calls it the "teacher" for the 4.3 series, and a 3B sibling is announced but not released. There is no paper or tech report. — [mer.vin, 2026-10-26](https://mer.vin/news/nanbeige4-3-33b-open-33b-agent-model-vs-qwen3-8-27b/); [Raschka gallery: Nanbeige 4.3 33B](https://sebastianraschka.com/llm-architecture-gallery/models/nanbeige-4-3-33b/); [NVIDIA NeMo AutoModel coverage](https://docs.nvidia.com/nemo/automodel/model-coverage/large-language-models/nanbeige/Nanbeige4.3-33B)
- **Nous Research Arete-27B**: released 2026-11-06. It is a fine-tune of Qwen3.8-27B (one source calls it a "values" fine-tune) with the same architecture, Apache-2.0, 262k. — [Raschka gallery](https://sebastianraschka.com/llm-architecture-gallery/); [morphllm coding roundup](https://www.morphllm.com/best-open-source-llm)
- **Devstral Small 2 (24B)**: released 2025-12-09, Apache-2.0, 256K context, and Mistral claims 68.0% on SWE-bench Verified. No newer Devstral or Mistral Small dense model was found for Jun–Nov 2026. The Devstral Small 1.1 docs name Mistral Small 4 as the successor. — [Mistral: Devstral 2 / Vibe CLI](https://mistral.ai/news/devstral-2-vibe-cli/); [Vercel AI Gateway](https://vercel.com/ai-gateway/models/devstral-small-2); [Mistral docs](https://docs.mistral.ai/models/devstral-small-1-1-25-07.md)
- **Qwen4**: one blog reports that **Qwen4-Max** launched on 2026-11-16 as a hosted, closed-weight API, with smaller open models "coming". The most recent source (2026-11-23) says no Qwen4 weights are published. A dense Qwen4-27B is speculation, not an announcement. — [betterclaw blog](https://www.betterclaw.io/blog/qwen-4-vs-qwen-3-8); [Medium](https://medium.com/data-science-in-your-pocket/qwen-4-is-stealth-announced-0f8217f0da38)
- **Thinking Machines Inkling 2 Small** scores 31 on the AA Intelligence Index, and its weights were still pending when AA wrote about it. **Inkling 2 Mini** is 26B total / 5.4B active (MoE). — [Artificial Analysis article](https://artificialanalysis.ai/articles/thinking-machines-releases-inkling-2-small-highest-scoring-open-weights-model-outside-of-chinia-upon-weights-release-it); [AA small open models](https://artificialanalysis.ai/models/open-source/small)
- **Out of range (dense but too big):** Mistral Medium 3.5 (128B dense, modified MIT with a revenue cap, about 70 GB at 4-bit) and Devstral 2 (123B). — [morphllm](https://www.morphllm.com/best-ai-model-for-coding); [Mistral](https://mistral.ai/news/devstral-2-vibe-cli/)
- **MoE reference points:** Qwen3.6-35B-A3B is 20.5 GB at Q4_K_M and keeps 262K on a 5090. — [toolhalla / hardware roundup](https://toolhalla.ai/blog/best-local-llms-rtx-5090-2026). Mellum2.1-12B-A2.5B-Thinking (card dated 2026-10-07) claims, vendor-only, 47.0% SWE-bench Verified and 82.0 LCB v6. — [gpuwerk, 2026-11-07](https://gpuwerk.com/blog/best-open-weight-coding-models/)

**Vendor coding/agentic claims (head-to-head tables)**
- **Qwen3.8-27B vs Qwen3.6-27B vs Muse Glimmer-30B (Qwen card, vendor):**
  - Terminal-Bench 2.1: 73.0 / 63.4 / 51.7
  - SWE-bench Pro: 61.7 / 53.5 / 51.2
  - LiveCodeBench v6: 90.3 / 83.9 / –
  - DeepSWE 1.1: 42.2 / 13.3 / –
  - IFBench: 79.5 / 69.1 / 77.0
  - GPQA-D: 89.2 / 87.8 / 83.5
  - HLE: 30.8 / 24.0 / 22.0
  - Qwen3.8-27B also scores OSWorld-Verified 84.3. No BFCL or tau numbers are published.
  - Source: [Qwen3.8-27B HF card](https://huggingface.co/Qwen/Qwen3.8-27B)
- **Nanbeige4.3-33B vs Qwen3.8-27B (Nanbeige card, vendor, unreplicated):**
  - Terminal-Bench 2.1: 80.9 vs 73.0
  - TB 4.0: 23.8 vs 6.3
  - DeepSWE: 65.5 vs 42.5
  - SWE-bench Pro: 60.3 vs 61.7 (Qwen wins)
  - Toolathlon-Verified: 70.4 vs 68.5
  - Tau3-Bench: 48.8 vs 48.5
  - Claw-Eval pass^3: 78.3 vs 75.2
  - GPQA-D: 89.5 vs 89.2 (Gemma4-31B 91.3)
  - AIME26: 95.2 vs 94.5
  - AA-LCR: 84.0 vs 82.0
  - Caveat: the benchmarks used mixed harnesses (Claude Code, Terminus 2, mini-swe-agent), and the card has internal inconsistencies.
  - Source: [mer.vin](https://mer.vin/news/nanbeige4-3-33b-open-33b-agent-model-vs-qwen3-8-27b/)
- **K2 Horizon 32B card (vendor table, AA-style evals): K2 Horizon / Qwen3.8-27B / Muse Glimmer / Granite 4.2 30B:**
  - TB 2.1: 62.6 / 79.8 / 51.7 / 26.6
  - tau3-Banking: 24.1 / 48.0 / 23.5 / 14.4
  - SciCode: 37.9 / 44.7 / 43.6 / 36.6
  - GPQA: 82.8 / 90.5 / 83.5 / 64.4
  - AA-LCR: 68.0 / 77.3 / 80.0 / 46.7
  - Here Qwen3.8-27B beats K2 Horizon 32B on almost every row. Note this TB 2.1 figure for Qwen (79.8) differs from Qwen's own 73.0.
  - Source: [IFM/K2-Horizon-32B](https://huggingface.co/IFM/K2-Horizon-32B)
- **Gemma 4 31B (Google, vendor):** LiveCodeBench v6 80.0%, AIME 2026 89.2%, Codeforces Elo 2150, GPQA-D 84.3%, τ2-bench Retail 86.4% (a blog says 76.9%, conflict unresolved). Google also reports it 3rd among open models on LMArena text. A Qwen comparison table gives it 52.0% SWE-bench Verified. — [DeepMind Gemma 4 page](https://deepmind.google/models/gemma/gemma-4/); [google/Gemma-4-31B HF](https://huggingface.co/google/Gemma-4-31B); [morphllm](https://www.morphllm.com/best-open-source-llm)

### Inferences
- **Nanbeige4.3-33B** is the strongest dense model on agentic terminal and SWE-style tasks if its claims hold, and AA's independent TB 4.0 run supports this (see Q2). It is also the least proven: about one month old, no tech report, no community tool-call reports found.
- **Qwen3.8-27B** is still the best-rounded dense choice. It has the best SWE-bench Pro (61.7, vendor), the cheapest KV cache, a mature llama.cpp/opencode path, and a large fine-tune ecosystem.
- **Muse Glimmer 30B** and **K2 Horizon 32B** are credible but trail Qwen3.8-27B on most rows, even in their own tables.
- **Gemma 4 31B** is a generalist and chat (Arena) pick, not an agentic-coding leader.

### Gaps
- No primary-source release blog was fetched for Muse Glimmer or Gemma 4. Specs come from Raschka, VentureBeat, Phoronix and the HF/DeepMind pages.
- No 2026 releases were found for Phi-5, Granite 5, a new OLMo (Olmo 3 32B/7B appear in the gallery index but without fetched specs), a dense Nemotron, Seed-OSS, Zhipu dense, or a Moonshot/Kimi dense model. This may be a search limitation rather than confirmed absence.
- K2 Horizon 32B's attention architecture and KV cost are undocumented (tech report pending).

---

## Q2. How do they rank on current (preferably independent) benchmarks?

### Takeaway
The only fresh **independent** comparisons covering these dense models are Artificial Analysis' (AA) runs. On AA's Progress Index v1 for small open models, the dense order is **Nanbeige4.3-33B (312) > Qwen3.8-27B xhigh (303) > Qwen3.8-27B medium (290) > K2 Horizon 32B (285) > Muse Glimmer High (267)**. On AA's Terminal-Bench 4.0 run, Nanbeige scores 29.8 against Qwen3.8-27B xhigh's 5.6. The classic boards are effectively stale, so most per-model coding numbers below are vendor claims: SWE-bench Verified's newest entry is Feb 2026, Aider polyglot was last updated Nov 2025, and LiveCodeBench's newest problem is Apr 2025.

### Cited Findings
- **AA small open-source models (4B–40B), Progress Index v1 (independent; page undated, © 2026):**
  - Nanbeige4.3-33B: 312
  - Inkling 2 Mini (MoE 26B/5.4B): 306
  - Qwen3.8 27B (Xhigh): 303
  - Qwen3.8 27B (Medium): 290
  - K2 Horizon 32B: 285
  - Qwen3.8 27B (Low): 283
  - K2 Horizon MoVA 36B-A4B (MoE): 281
  - Muse Glimmer (High): 267
  - K2 Horizon 7B: 263
  - Qwen3.8 27B (non-reasoning): 262
  - Qwen3.6-35B-A3B (MoE): 261
  - Source: [Artificial Analysis – Small Open Source Models](https://artificialanalysis.ai/models/open-source/small)
- **AA Intelligence Index v5:** Nanbeige4.3-33B scores 20.4 total (Coding 18.3, Knowledge Work 32.7, General 23.8, Science 6.8). — [Raschka gallery: Nanbeige](https://sebastianraschka.com/llm-architecture-gallery/models/nanbeige-4-3-33b/). Index v5 relies mostly on private test data, and open-weight models dropped sharply under it. — [trendingtopics.eu](https://www.trendingtopics.eu/artificial-analysis-index-v5-open-weight-models/)
- **Muse Glimmer on the AA Intelligence Index:** reported as 35 in one source and 6.3 in another, which is unreconciled. — [search summary across VentureBeat/others](https://venturebeat.com/ai/meta-returns-to-open-source-with-muse-glimmer-an-apache-2-0-licensed-30b-parameter-ai-model-optimized-for-agents-available-now/). Raschka says Muse Glimmer sits "slightly behind Qwen3.6" on the AA index. — [Raschka Muse Glimmer notes](https://www.sebastianraschka.com/blog/2026/muse-glimmer-30b-architecture-notes.html)
- **AA Terminal-Bench 4.0 run (independent, read 2026-11-07):**
  - Nanbeige4.3-33B: 29.8 (FrontierCode 2.0: 10.7)
  - Qwen3.8 27B (Xhigh): 5.6 (FrontierCode 2.0: 14.9)
  - For scale: Kimi K3.1 Pro 67.2, GLM-5.3 41.9.
  - The Qwen3.8-27B HF eval box also shows TB4 = 5.6 from AA.
  - Sources: [gpuwerk](https://gpuwerk.com/blog/best-open-weight-coding-models/); [Qwen3.8-27B HF card](https://huggingface.co/Qwen/Qwen3.8-27B)
- **SWE-rebench (Nebius, independent):** Qwen3.6-27B scores 31.2% (window 2026-05-15 to 07-01). — [gpuwerk](https://gpuwerk.com/blog/best-open-weight-coding-models/). BenchLM's SWE-rebench snapshot of 2026-11-07 lists Qwen3.5-27B at 58.9%. It uses a different task window and scale, so it is not comparable. No Qwen3.8-27B, Nanbeige or Muse Glimmer SWE-rebench entries were found. — [BenchLM SWE-rebench](https://benchlm.ai/benchmarks/swe-rebench)
- **Stale classic boards (as of Nov 2026):**
  - SWE-bench Verified's newest entry is 2026-02-26.
  - Aider Polyglot was last updated 2025-11-20; its best open entry is DeepSeek-V3.2-Exp at 74.2%, with no dense 7B–40B entry.
  - LiveCodeBench's newest public problem is from April 2025.
  - The official Terminal-Bench 4.0 board (updated 2026-10-23) lists only GLM-5.3 and GLM-5.3-Flash among open models.
  - Source: [gpuwerk](https://gpuwerk.com/blog/best-open-weight-coding-models/)
- **Vendor-only numbers to treat as claims:**
  - Qwen3.8-27B: SWE-bench Pro 61.7, LCB v6 90.3 ([Qwen card](https://huggingface.co/Qwen/Qwen3.8-27B))
  - Nanbeige4.3-33B: TB 2.1 80.9, DeepSWE 65.5 ([mer.vin](https://mer.vin/news/nanbeige4-3-33b-open-33b-agent-model-vs-qwen3-8-27b/))
  - Qwen3.6-27B: SWE-bench Verified 77.2, SWE-bench Pro 53.5 ([morphllm](https://www.morphllm.com/best-open-source-llm))
  - Devstral Small 2: SWE-bench Verified 68.0 ([Mistral](https://mistral.ai/news/devstral-2-vibe-cli/))
  - Gemma 4 31B: LCB v6 80.0 ([DeepMind](https://deepmind.google/models/gemma/gemma-4/))
- **Tool-calling benchmarks (vendor):**
  - Tau3-Bench: Nanbeige 48.8 vs Qwen3.8 48.5.
  - tau3-Banking (K2 card): Qwen3.8 48.0, K2 Horizon 24.1, Muse Glimmer 23.5, Granite 4.2 14.4.
  - Gemma 4 31B τ2-Retail: 86.4.
  - No BFCL numbers were found for any of these models.
  - Sources: [mer.vin](https://mer.vin/news/nanbeige4-3-33b-open-33b-agent-model-vs-qwen3-8-27b/); [K2 Horizon card](https://huggingface.co/IFM/K2-Horizon-32B); [DeepMind](https://deepmind.google/models/gemma/gemma-4/)

### Inferences
- The TB 4.0 gap (Nanbeige 29.8 vs Qwen3.8 5.6 on AA's independent run) is the clearest independent signal that Nanbeige4.3-33B is stronger at long-horizon terminal agent work. Qwen3.8-27B still slightly edges it on SWE-bench Pro (vendor) and on AA FrontierCode (14.9 vs 10.7).
- The two models look close overall: AA Progress 312 vs 303. The gap is far smaller than the vendor tables suggest.
- Because SWE-bench Verified, Aider and LCB public boards are stale, any SWE-bench Verified number for a model released after Feb 2026 is vendor-run.

### Gaps
- No LMArena rank was found for any of these dense models except Google's own "3rd open model" claim for Gemma 4 31B.
- No BFCL v3/v4 results were found for Qwen3.8-27B, Nanbeige, Muse Glimmer, K2 Horizon or Gemma 4.
- No independent SWE-bench Pro run was found for any dense 7B–40B model.
- AA per-model Intelligence/Coding/Agentic index values for Qwen3.8-27B, Muse Glimmer and K2 Horizon were not visible on the fetched AA page.

---

## Q3. Context length, KV cache cost, and practical fit on 32 GB at 128k / 256k

### Takeaway
Architecture decides 128k+ fit more than parameter count does. The **Qwen3.6/3.8-27B family** (and its derivatives Swift, Arete, BTL-3, Bonsai) costs only **64 KiB/token**, so 128k = 8 GiB and 256k = 16 GiB. It is the only dense family that does **256k on one 5090** comfortably (Q4 weights + q8 KV). **Muse Glimmer** (52 KiB/token) is cheap but capped at about 131k. **Gemma 4 31B** fits 128k at Q4 (about 30 GB measured) but not 256k. **Nanbeige4.3-33B** (208 KiB/token, plain GQA) needs KV quantization even for 128k, and 256k is impractical. Granite 4.1 30B (256 KiB/token) is a poor fit.

### Cited Findings

**Per-model KV cache and quantized sizes**

- **Qwen3.8-27B / Qwen3.6-27B / Arete / BTL-3:** 64 KiB/token bf16, from 16 full-attention layers out of 64 (the rest are Gated DeltaNet with fixed-size state). — [Raschka gallery](https://sebastianraschka.com/llm-architecture-gallery/)
  - This matches the local AGENTS.md measurement for Bonsai 2: 32k = 2 GB, 128k = 8 GB, 262k = 16 GB. — `C:\Dev\local-llm\AGENTS.md`
  - Quant sizes: Ollama qwen3.8:27b Q4_K_M is 18 GB; Unsloth UD-Q4_K_XL is 17.6 GB; qwen3.6:27b Q4_K_M is 17 GB, with an NVFP4 coding quant at 20 GB and MXFP8 at 31 GB. — [morphllm best-ollama (verified 2026-10-16, updated 11-11)](https://www.morphllm.com/best-ollama-models); [gpuwerk](https://gpuwerk.com/blog/best-open-weight-coding-models/)
  - Measured on a **5090** (single user, Medium post): Qwen3.8-27B via llama.cpp + Claude Code used about 27.4 GB of dedicated VRAM at 128K, with about 95 tok/s on longer outputs. — [Medium: Running Qwen3.8–27B with Claude Code on an RTX 5090](https://medium.com/@mehmetalisepici/running-qwen3-8-27b-locally-with-claude-code-on-an-rtx-5090-9ccbea8ae49c)
  - Measured on a **3090 24 GB** (2026-09-30): Q4_K_M (16.8 GB file) + q8_0 KV at 131,072 context peaked at 22,162 MiB. — [zjshen14 blog](https://zjshen14.github.io/en/blog/local-qwen-opencode-3090/)
- **Muse Glimmer 30B:** 52 KiB/token bf16. It uses a 3:1 sliding-window : global layout (39 + 13 layers), 32 Q / 2 KV heads with gated attention, and a 131,072 context. — [Raschka Muse Glimmer notes](https://www.sebastianraschka.com/blog/2026/muse-glimmer-30b-architecture-notes.html); [Raschka gallery](https://sebastianraschka.com/llm-architecture-gallery/). About 18 GB at 4-bit. — [VentureBeat](https://venturebeat.com/ai/meta-returns-to-open-source-with-muse-glimmer-an-apache-2-0-licensed-30b-parameter-ai-model-optimized-for-agents-available-now/)
- **Gemma 4 31B:**
  - Layout: 60 layers (50 sliding-window with a 1,024-token window, 10 global). Only the global layers grow with context. Full-context 262k KV is about 20.78 GiB bf16. — [Kaitchup](https://kaitchup.substack.com/p/gemma-4-31b-and-26b-a4b-architecture)
  - Raschka gives 850 KiB/token with no window cap, which only applies if the runtime does not implement SWA caching. — [Raschka gallery](https://sebastianraschka.com/llm-architecture-gallery/)
  - Another guide claims 44 GB at 128K FP16, which conflicts with the figures above. — [search summary, dev.to guides](https://dev.to/thurmon_demich/how-much-vram-for-gemma-4-every-variant-explained-3p8k)
  - Measured on a 5090 with llama.cpp: Q4_K_M at 128K used about 30 GB (2 GB headroom), decoding at 61 tok/s at 4K and 43 tok/s at 128K. 256K needs about 40 GB, so it does not fit. — [markaicode RTX 5090 Gemma 4 bench](https://markaicode.com/benchmarks/gemma-4-llamacpp-benchmark/)
  - Ollama gemma4:31b download is 20 GB. — [morphllm best-ollama](https://www.morphllm.com/best-ollama-models)
- **Nanbeige4.3-33B:** 208 KiB/token bf16 from 52 GQA layers × 8 KV heads × 128 dim. That is about 54 GB at 262k and 109 GB at 524k. — [mer.vin](https://mer.vin/news/nanbeige4-3-33b-open-33b-agent-model-vs-qwen3-8-27b/); [Raschka gallery](https://sebastianraschka.com/llm-architecture-gallery/models/nanbeige-4-3-33b/). Q4_K_M is 20.8 GB and "fits a 32 GB GPU", but gpuwerk does not state the context. — [gpuwerk](https://gpuwerk.com/blog/best-open-weight-coding-models/). Community GGUF (incl. Q4_K_S), NVFP4, FP8, EXL3 and MLX builds appeared on 25–26 Oct. — [mer.vin](https://mer.vin/news/nanbeige4-3-33b-open-33b-agent-model-vs-qwen3-8-27b/)
- **Granite 4.1 30B:** 256 KiB/token bf16, 131k max context. — [Raschka gallery](https://sebastianraschka.com/llm-architecture-gallery/)
- **Devstral Small 2 24B:** 256K context; Ollama devstral:24b is 14 GB. — [Mistral](https://mistral.ai/news/devstral-2-vibe-cli/); [morphllm best-ollama](https://www.morphllm.com/best-ollama-models)
- **K2 Horizon 32B:** native 524,288 context. KV architecture not published. — [IFM card](https://huggingface.co/IFM/K2-Horizon-32B)

**Computed fit on a 32 GB card**

KV at 128k / 256k = per-token figure × context. Weight sizes come from the sources above. The q8 and q4 KV columns are simple halving and quartering.

| Model | Weights (Q4-ish) | KV 128k bf16 / q8 / q4 | KV 256k bf16 / q8 | Fits 128k on 32 GB? | Fits 256k? |
|---|---|---|---|---|---|
| Qwen3.8-27B (and 3.6, Swift, Arete) | 16.8–18 GB | 8 / 4 / 2 GiB | 16 / 8 GiB | Yes, even bf16 KV (≈26–27 GB; measured 27.4 GB) | Yes with q8 KV (≈26–27 GB); bf16 KV ≈34 GB, too tight |
| Ternary Bonsai 2 27B PQ2_0 | 7.2 GB | 8 GiB | 16 GiB | Yes (≈21 GB, local measurement) | Yes, bf16 KV (≈25 GB) |
| Muse Glimmer 30B | ≈18 GB | 6.5 / 3.3 GiB | n/a (131k max) | Yes | No (context cap) |
| Gemma 4 31B (SWA-aware runtime) | ≈18–20 GB | ≈10.8 GiB (computed from Kaitchup per-layer numbers) | ≈20.8 GiB | Yes, ≈30 GB measured, little headroom | No (≈40 GB) |
| Nanbeige4.3-33B | 20.8 GB (Q4_K_M) | 26 / 13 / 6.5 GiB | 52 / 26 GiB | Only with q4 KV (≈27–28 GB) or with smaller weights (IQ4_XS/Q3) + q8 KV | No, short of extreme quantization |
| Granite 4.1 30B | ≈17–18 GB | 32 / 16 / 8 GiB | n/a (131k max) | Only with q4 KV | No |

### Inferences
- For "128k+ usable" with headroom for compute buffers and a desktop, the Qwen3.8-27B family is the clear dense winner on memory efficiency. It is the only dense line where 256k is realistic on one 5090 at Q4/Q5 weights.
- Nanbeige4.3-33B's 3.25x heavier KV is the main practical cost of its better agentic scores. Pushing KV to q4 may itself hurt long-context retrieval, which has not been verified for this model.
- Most likely fit for Nanbeige at 128k on 32 GB: Q4_K_M weights (20.8 GB) + q8_0 K / q4_0 V, or IQ4_XS weights + q8_0 KV. This is unmeasured and should be tested before relying on it.
- Q5/Q6 of the Qwen3.8-27B family should still fit 128k: Q6_K is roughly 22 GB by bits-per-weight scaling, plus 8 GiB KV, which is near the limit. No Q5/Q6 file sizes were retrieved.

### Gaps
- No measured 5090 VRAM or tok/s for Nanbeige4.3-33B, Muse Glimmer or K2 Horizon at 128k. The gpuwerk 86 tok/s figure for Nanbeige is a bandwidth ceiling, not a measurement.
- No Q5/Q6/FP8/NVFP4 file sizes were retrieved for most models, except Qwen3.6 NVFP4 (20 GB) and MXFP8 (31 GB).
- The 64 KiB/token figure for the Qwen DeltaNet hybrids excludes the fixed recurrent state of the DeltaNet layers (small, context-independent; size not found).

---

## Q4. Tool-calling reliability reports from local users

### Takeaway
Local reports exist mainly for **Qwen3.8-27B** under llama.cpp + `--jinja` + opencode, and they are positive. Tool calls parse cleanly, and most failures come from reasoning exhausting the output budget, not from malformed calls. That matches this machine's own findings for Bonsai (budget 8192 → 0 content chars). No r/LocalLLaMA threads or user reports turned up for Nanbeige4.3-33B, Muse Glimmer or K2 Horizon.

### Cited Findings
- **RTX 3090 report (2026-09-30), Qwen3.8-27B Q4_K_M:**
  - Setup: llama.cpp b11146, opencode 2.0.20, 131k context, q8_0 KV, `--jinja --reasoning-format deepseek`.
  - Chat, single tool calls, synthetic round-trips and streamed tool calls **all passed**.
  - First attempts passed 31/40 independent checks across 4 tasks. The two failures were not tool-call errors: one ran out of output during reasoning (no patch), the other timed out.
  - Decode was 36 tok/s at 2k and 21 tok/s at 120k.
  - Source: [zjshen14 blog](https://zjshen14.github.io/en/blog/local-qwen-opencode-3090/)
- **Looping in opencode:** a LoRA adapter card (vendor-style, unverified) says base Qwen3.8-27B got stuck repeating the same command on a SWE-bench Pro task in OpenCode until it hit 100 steps, and that the adapter finished in 17 tool calls. — [harness-hub/Qwen3.8-27B-opencode-adapted](https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted)
- **Chat template and parser:** a community opencode + llama.cpp setup for Qwen3.8-27B uses `--jinja` with a custom chat template. For vLLM it uses the `qwen3_coder` tool parser (the adapter card uses `qwen3_xml`). For Qwen3.5-27B, a corrected template fixed system-message ordering that opencode relies on. — [komikndr gist](https://gist.github.com/komikndr/b17955e1a80ce6ede9a3115f16216bc5); [aayushgarg.dev](https://aayushgarg.dev/posts/2026-03-29-local-llm-opencode/)
- **Nanbeige4.3-33B card recommendations:**
  - Prefer the XML tool-call format (JSON is supported).
  - Set `preserve_thinking=True` for agents.
  - Use temp 1.0 / top_p 0.95 for agentic work.
  - Serve with `--reasoning-parser qwen3 --tool-call-parser qwen3_coder` (SGLang/vLLM).
  - The card's examples use TP=4, and its Transformers example needs `trust_remote_code=True`. NVIDIA's NeMo docs say it loads natively as Llama, which conflicts with that.
  - Sources: [mer.vin](https://mer.vin/news/nanbeige4-3-33b-open-33b-agent-model-vs-qwen3-8-27b/); [NVIDIA NeMo](https://docs.nvidia.com/nemo/automodel/model-coverage/large-language-models/nanbeige/Nanbeige4.3-33B)
- **Ollama tools filter:** qwen3.8:27b and qwen3.6:27b are listed with tool support (Nov 11). No tool flag is stated for gemma4:31b or devstral:24b on that page. — [morphllm best-ollama](https://www.morphllm.com/best-ollama-models)
- **This machine (2026-09-18), from `C:\Dev\local-llm\AGENTS.md`:**
  - Bonsai 2 27B on the PrismML llama-server with `--jinja` gave a single clean `tool_calls` at temp 0.65 but triple-fired at temp 1.0.
  - Swift-27B via Ollama had zero tool misfires at temp 1.0.
  - NInfer's Qwen3.8 `<tool_call>` XML landed as text in opencode, a parser-shape mismatch.

### Inferences
- With Qwen3.8-family models in opencode, the dominant failure mode is the thinking budget versus the 4096-token output window, not JSON formatting. Capping reasoning (`--reasoning-budget 2048` or medium effort) matters more than model choice.
- Nanbeige4.3-33B shares Qwen3-style reasoning and tool-call conventions (qwen3 parsers), so llama.cpp `--jinja` will likely work, but this is untested. Its XML tool format is the same shape that broke NInfer + opencode here, so check llama-server's parsed `tool_calls` output before adopting it.

### Gaps
- No r/LocalLLaMA threads surfaced in search. Tool-call reliability for Nanbeige4.3-33B, Muse Glimmer, K2 Horizon, Gemma 4 31B and Devstral Small 2 in llama.cpp/opencode is unreported in the sources found.
- No BFCL-style independent tool-calling scores for any dense 7B–40B model released in 2026.

---

## Q5. Licenses

### Takeaway
Almost every relevant dense model is Apache-2.0. The exception that matters for this setup is **Swift (UkisAI)**: its adapted weights use the custom Swift Open License v1.0, which is free below US$1M annual revenue.

### Cited Findings
- **Apache-2.0** — [Raschka gallery](https://sebastianraschka.com/llm-architecture-gallery/); [IFM card](https://huggingface.co/IFM/K2-Horizon-32B); [VentureBeat](https://venturebeat.com/ai/meta-returns-to-open-source-with-muse-glimmer-an-apache-2-0-licensed-30b-parameter-ai-model-optimized-for-agents-available-now/); [Mistral](https://mistral.ai/news/devstral-2-vibe-cli/); [Together](https://www.together.ai/models/prism-ml-ternary-bonsai-27b)
  - Qwen3.8-27B, Qwen3.6-27B
  - Gemma 4 31B/12B (a change from Gemma 3's custom Gemma license)
  - Muse Glimmer 30B (unlike Meta's earlier Llama license)
  - Nanbeige4.3-33B, K2 Horizon 32B
  - Granite 4.1 30B
  - Arete-27B, BTL-3
  - Devstral Small 2
  - Ternary Bonsai 2 27B
- **Swift 1.5 (UkisAI):**
  - The Swift Open License v1.0 covers UkisAI's adapted weights; the base model stays Apache-2.0.
  - Free for personal, research and commercial use up to US$1M gross annual revenue (including affiliates).
  - Above that, a separate Swift Enterprise License is required.
  - Source: [ukisai/Swift-1.5-Qwen3.8-27b](https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b)
- **Non-Apache, out of range:** Devstral 2 (123B) and Mistral Medium 3.5 use a modified MIT license with revenue caps. — [Mistral](https://mistral.ai/news/devstral-2-vibe-cli/); [morphllm](https://www.morphllm.com/best-ai-model-for-coding)

### Inferences
- For a personal machine, licensing does not separate the dense candidates. Only Swift carries a revenue-gated custom license.

### Gaps
- The DavidAU TURBO / Cold-Fusion merge license was not confirmed. The local AGENTS.md says Apache-2.0, unverified against the current card.

---

## Q6. Is Qwen3.8-27B (and Swift / DavidAU TURBO / NEO-CODER) still competitive? Any news on PrismML Ternary Bonsai 2 27B?

### Takeaway
**Qwen3.8-27B is not superseded within its own lineage.** No Qwen4 open weights exist as of 2026-11-23. It remains a top-two dense model on AA's independent small-model index (303, against Nanbeige 312). It also has the best memory profile for 128k–256k. **Nanbeige4.3-33B** (2026-10-24) is the only dense model with independent evidence of being stronger on agentic terminal tasks.

**Swift has a newer release, Swift 1.5**, with vendor claims of better coding than base Qwen3.8 at fewer thinking tokens. The local Ollama build is "Swift-1.0".

**Bonsai:** no newer 27B release since Bonsai 2 (2026-09-17). PrismML added 2B/4B/9B Bonsai 2 models on 2026-10-15. No independent benchmark audit was found.

### Cited Findings

**Qwen3.8-27B standing**
- Third-party Nov 2026 roundups call it the most-cited dense pick: SWE-bench Pro 61.7 (vendor), Apache-2.0, 262K. — [morphllm](https://www.morphllm.com/best-open-source-llm)
- The AA small-model ranking puts it 2nd among dense models behind Nanbeige. — [AA](https://artificialanalysis.ai/models/open-source/small)
- Its AA TB 4.0 score of 5.6 is weak against Nanbeige's 29.8. — [gpuwerk](https://gpuwerk.com/blog/best-open-weight-coding-models/)
- It supersedes Qwen3.6-27B on every vendor row: TB 2.1 73.0 vs 63.4, SWE-Pro 61.7 vs 53.5, DeepSWE 42.2 vs 13.3. — [Qwen card](https://huggingface.co/Qwen/Qwen3.8-27B)

**Swift**
- **Swift 1.0** claims 58.3% fewer thinking tokens with "<1% loss" and a 1.95x speed-up (vendor). A third-party review notes losses on AIME, HMMT, IFBench and Terminal-Bench versus the BF16 base. — [ukisai/Swift-Qwen3.8-27B](https://huggingface.co/ukisai/Swift-Qwen3.8-27B); [Hackernoon review](https://hackernoon.com/swift-qwen38-27b-cuts-reasoning-tokens-without-sacrificing-much-accuracy)
- **Swift 1.5 vs Qwen3.8-27B (vendor, collection updated Oct 8; quant benchmark file dated 2026-09-21):** — [ukisai/Swift-1.5-Qwen3.8-27b](https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b)
  - Gains: LiveCodeBench v6 81.71% vs 76.76%; Terminal-Bench 2.1 72.13 vs 69.21.
  - Losses: AIME26 96.00 vs 98.67; IFBench 72.07 vs 73.53.
  - Thinking-token reduction (mean): 24.5% on LCB, 16.3% on TB 2.1, 41.9% on GPQA. By effort: 41.9% at xhigh, 24.8% at medium.
  - Trails the base at medium effort on GPQA (82.22 vs 84.14).
  - GGUF repos: ukisai/Swift-1.5-Qwen3.8-27B-GGUF, plus a smaller GSQ-RCO GGUF at 8–12 GB.
  - Note: Qwen's own card gives 90.3 on LCB v6, while Swift's harness gives the base 76.76. Different harnesses, so do not compare across the two cards.
- Other Swift derivatives: vwdubb/Swift-Qwen3.8-27B-Uncensored-MTP-Terse-Coder (an abliterated merge) and glyd/Qwen3.8-27B-swift. — [featherless](https://featherless.ai/models/vwdubb/Swift-Qwen3.8-27B-Uncensored-MTP-Terse-Coder); [HF glyd](https://huggingface.co/glyd/Qwen3.8-27B-swift)

**DavidAU**
- Current Qwen3.8 work centres on **Qwen3.8-27B-Cold-Fusion-GAIN-V1.1**, released as NEO-CODER MAX DiMatrix GGUFs (incl. an MTP variant). The card states it is "NOT a heretic / uncensored version".
- A separate **TURBO-Fable-Cold-Fusion-...-Heretic-Uncensored** line exists, which a Hackernoon review describes as a "faster-thinking uncensored" fine-tune.
- No independent benchmarks were found for either.
- Sources: [friendli DavidAU Cold-Fusion](https://friendli.ai/models/DavidAU/Qwen3.8-27B-Cold-Fusion-GAIN-V1.1); [Palo Alto insights listing](https://insights-db.paloaltonetworks.com/models/DavidAU/Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NM-DAU-NEO-MAX-MTP-GGUF/6d512211beac06dfbf0d714fa0fa4b4cf88e90c8/versions); [friendli TURBO](https://friendli.ai/models/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU); [Hackernoon TURBO review](https://hackernoon.com/qwen38-27b-turbo-review-a-faster-thinking-uncensored-qwen-fine-tune)

**Other Qwen3.8-27B fine-tunes**
- Nous **Arete-27B** (2026-11-06) and **BTL-3** (2026-07-20, LoRA). — [Raschka gallery](https://sebastianraschka.com/llm-architecture-gallery/)
- harness-hub **Qwen3.8-27B-opencode-adapted**, a LoRA tuned for opencode looping (vendor claim). — [HF](https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted)

**PrismML Bonsai**
- **Ternary Bonsai 2 27B** is based on Qwen3.8-27B and launched 2026-09-17 (press release); OpenRouter lists 09-18. PrismML claims it retains more than 98% of full-precision aggregate performance, versus 95% for the first Ternary Bonsai 27B, which was based on Qwen3.6. One report gives an aggregate of 83.9 vs 85.4 for Qwen3.8-27B. — [PR Newswire/Morningstar](https://www.morningstar.com/news/pr-newswire/20260917sf50707/prismml-launches-bonsai-2-27b-its-most-capable-model-yet); [SiliconANGLE](https://siliconangle.com/2026/09/18/prismml-launches-bonsai-2-27b-a-high-intelligence-ai-model-so-small-it-fits-on-consumer-hardware/embed/)
- Listing confusion: Together and LM Studio pages describe the **older Qwen3.6-based** Ternary Bonsai 27B (80.5 vs 85.0 FP16, 95% retention). OpenRouter's "ternary-bonsai-2-27b-20260918" page describes the Qwen3.8-based Bonsai 2 (98.2% across 14 thinking-mode benchmarks, 262K, tool calling, image input). — [Together](https://www.together.ai/models/prism-ml-ternary-bonsai-27b); [LM Studio](https://lmstudio.ai/models/bonsai-27b); [OpenRouter](https://openrouter.ai/prism-ml/ternary-bonsai-2-27b-20260918)
- **Semi-independent critique:** a Medium/gitconnected article argues the effective average is about 2.2 bits/weight, not the advertised figure. It reports AIME 2026 at 78.6 vs 94.58 for full precision, but that figure is for the **2-bit** build, not the ternary one. — [levelup.gitconnected](https://levelup.gitconnected.com/bonsai-2-how-a-27b-model-fits-in-6-gb-ba073667f269)
- A Computerwoche hands-on of the 1-bit Bonsai 27B exists but was not fetched. — [Computerwoche](https://www.computerwoche.de/article/4214889/bonsai-27b-1-bit-llm-im-test.html)
- **Newer releases:** Bonsai 2 **2B / 4B / 9B** were announced 2026-10-15 (0.43 / 0.95 / 2.0 GB, Apache-2.0; reportedly Qwen3.5-based per one aggregator). No newer 27B release was found up to 2026-11-25. — [latenode](https://latenode.com/news/prismml-expands-bonsai-2-with-2b-4b-and-9b-open-models); [digg](https://digg.com/tech/z269245k)

**Local A/B on this machine (2026-09-18, AGENTS.md)**
- LRU-cache task results:
  - Bonsai/medium: 152 s, 17/17 tests.
  - Swift 1.0: 92 s, 16/16.
  - TURBO: 101 s, 12/12 (needed 3 edits).
- Swift 1.0 was chosen as the local daily driver. — `C:\Dev\local-llm\AGENTS.md`

### Inferences
- **Keep the Qwen3.8-27B base.** Swift 1.5 is a low-risk upgrade from the locally installed Swift 1.0: same architecture, same 64 KiB/token KV, and GGUFs available. The revenue-capped license is irrelevant for personal use.
- **Worth one A/B test:** Nanbeige4.3-33B is the only dense model that might beat the Swift/Qwen3.8 combination on agentic coding. Test it at 64k–128k with quantized KV in the existing C:\Dev\bench sandboxes, expecting lower decode tok/s from 33B dense weights and a heavier KV cache.
- **Bonsai 2 27B stays a memory/speed niche pick.** It is the only way to get 256k on 32 GB with bf16 KV at about 25 GB. Its quality claims are vendor-only.
- **TURBO / Cold-Fusion merges** have no evaluation beyond community reviews and this machine's A/B test, where TURBO was the weakest result.
- **What Qwen3.8-27B supersedes:** Qwen3.6-27B, Qwen3.5-27B, and Gemma 3 27B. Gemma 4 31B, Granite 4.1/4.2 30B, Devstral Small 2 (Dec 2025) and Muse Glimmer 30B trail it on agentic coding, by vendor tables and the AA index.

### Gaps
- No independent (third-party harness) evaluation of Ternary Bonsai 2 27B or Swift 1.5 was found. All retention and token-savings numbers are vendor claims.
- No license or benchmark data was retrieved for the DavidAU TURBO line.
- Swift 1.5's exact release date is not stated on its card; collection "Updated Oct 8" is the best proxy.
- The Qwen4 open-weight timeline is unconfirmed, and a Qwen4-27B release could reset this ranking soon.
