# Open-weight MoE LLMs and quantization formats for a single RTX 5090 (32GB, Blackwell), as of 2026-11-25

Research date: 2026-11-25. Hardware: 1x RTX 5090 32GB (1792 GB/s), Windows 11 + WSL2.

**What I assumed about RAM.** The offload sections use three tiers of system RAM: **64GB** (common desktop), **128GB** (2x64 or 4x32 DDR5), and **192-256GB** (4x48/4x64 DDR5, or workstation/server). For decode speed with experts in RAM, I assume dual-channel desktop DDR5-6000 to 6400, which is about 90-100 GB/s theoretical.

**How reliable the sources are.** Much of the late-2026 web coverage comes from SEO-style aggregator blogs (openclawdc, insiderllm, developersdigest and similar). Their figures are often estimated or community-sourced, and some pages have internal inconsistencies. I cite primary sources (Hugging Face model cards, lab blogs, Artificial Analysis) where I could reach them, and I flag each figure as:
- **[vendor]**: reported by the lab that made the model.
- **[independent]**: Artificial Analysis or a third-party measurement.
- **[community]**: forum or blog numbers that were not independently reproduced.
- **[estimate]**: no measurement behind it.

## 1. Which MoE models from roughly June to November 2026 are top-tier for coding, agentic work and reasoning, and fit this hardware?

### Takeaway
Two MoEs fit fully in VRAM and are the strongest small-active options:
- **Qwen3.6-35B-A3B** (Apr 2026). It is slightly older than the window but is still the reference small MoE (AA Intelligence Index 32).
- **Poolside Laguna XS 2.1** (33B-A3B, 2026-07-02, 70.9% SWE-bench Verified [vendor]).

NVIDIA's **Nemotron 3.5 Lightning 30B-A3B** (2026-08-11) is faster and ships native NVFP4, but it scores lower (AA Index 24).

For the "VRAM + large RAM" tier, the standout new model is **Qwen3.8-Flash-Next 125B-A6B** (Aug 2026). Its vendor coding scores are near frontier (SWE-bench Pro 62.5). The Q4 GGUF is about 94 GiB, so it needs roughly 128GB RAM for comfortable expert offload.

Larger options, each needing very large RAM or extreme quantization:
- **GLM-5.3-Flash** (320B-A18B, MIT, 2026-08-26).
- **DeepSeek V4 Flash** (284B-A13B, MIT; V4.1 Flash released 2026-10-17).

### Cited Findings

**Fits fully in 32GB VRAM (about 3B active)**

**Qwen3.6-35B-A3B** (Alibaba, released 2026-04-22, so slightly before the June to November window)
- Size and speed: 35B total, 3B active. Q4_K_M is about 22GB. Decode is about 234 tok/s at short context, falling to about 111 tok/s at 32K. Prefill is about 6,600 tok/s at 4K. At 147K context it uses about 31GB VRAM and decodes at about 52 tok/s, prefilling at about 670 tok/s. [community, llama.cpp] — [InsiderLLM 5090 benchmarks, updated 2026-11-23](https://insiderllm.com/guides/rtx-5090-local-ai-benchmarks/)
- Artificial Analysis Intelligence Index: **32**. Comparisons from the same source: gpt-oss-120b scores 24 and Nemotron 3.5 Lightning scores 24. [independent] — [Artificial Analysis, 2026-08-11](https://artificialanalysis.ai/articles/nemotron-3-5-lightning-launch)
- Coding benchmarks, as Poolside's comparison table quotes them: SWE-bench Verified 73.4, SWE-bench Multilingual 67.2, SWE-bench Pro 49.5, Terminal-Bench 2.0 51.5. These are vendor-style figures quoted by a competitor, not independent. — [Poolside Laguna XS 2.1 model card / blog](https://huggingface.co/poolside/Laguna-XS-2.1); [Poolside blog](https://poolside.ai/blog/introducing-laguna-xs-2-1)
- One guide still calls it the 5090's best overall model in late 2026. The newer Qwen 3.7-Max is API-only. [community] — [InsiderLLM](https://insiderllm.com/guides/rtx-5090-local-ai-benchmarks/)
- **No official Qwen3.8 "A3B" MoE exists.** A Qwen3.8-35B-A3B entry appeared in a ModelScope commit around 2026-08-18. It was then replaced with Qwen3.8-27B IDs, a "fix wrong model-ids" change. As of September, a write-up found no confirmed Qwen3.8-35B checkpoint. — [kie.ai](https://kie.ai/blog/what-is-qwen3-8-35b); [ia4pymes leak report](https://ia4pymes.tech/en/blog/qwen-3-8-35b-a3b-moe-leak-modelscope-sme-efficiency-2026)

**Poolside Laguna XS 2.1** (released 2026-07-02)
- Size, context and license: 33B total, 3B active, 262,144-token context. License is **OpenMDW-1.1**; the previous XS.2 was Apache-2.0.
- Checkpoints: BF16, FP8, **NVFP4** and INT4 on Hugging Face. GGUF is "planned".
- Benchmarks [vendor]: SWE-bench Verified **70.9**, SWE-bench Multilingual 63.1, SWE-bench Pro 47.6, Terminal-Bench 2.0 37.5. Qwen3.6-35B-A3B is higher on all four in Poolside's own table.
- Sources: [Poolside blog](https://poolside.ai/blog/introducing-laguna-xs-2-1), [HF poolside/Laguna-XS-2.1](https://huggingface.co/poolside/Laguna-XS-2.1), [HF INT4](https://huggingface.co/poolside/Laguna-XS-2.1-INT4)
- Estimated speed on a 5090: Q4_K_M about 20GB at 45-60 tok/s, with about 64K context fitting. These are unmeasured estimates. — [OpenClaw DC 5090 picks, 2026-07-24/08-08](https://openclawdc.com/blog/best-local-llm-rtx-5090/)

**NVIDIA Nemotron 3.5 Lightning 30B-A3B** (released 2026-08-11)
- Architecture: hybrid Mamba-2 + attention + MoE. 31.6B total and 3.6B active per AA; the Hugging Face listing shows 33B, likely including the drafter/MTP weights. Context up to **1M tokens**.
- License: **OpenMDW-1.1**, commercial use allowed.
- Weights: ships **NVFP4 and BF16**.
- Artificial Analysis results [independent]:
  - Intelligence Index **24**, up from 15 for Nemotron 3 Nano.
  - Terminal-Bench v2.1: 24%.
  - GDPval-AA v2: Elo 824.
  - NVFP4 shows "minimal degradation".
  - About 670 tok/s median on a pre-release DeepInfra NVFP4 endpoint (datacenter, not a 5090).
  - Sources: [Artificial Analysis launch article](https://artificialanalysis.ai/articles/nemotron-3-5-lightning-launch), [HF NVFP4 card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4)
- NVIDIA also ships companion speculative-decoding draft checkpoints: **-NVFP4-DSpark** and **-NVFP4-DFlash**. — [HF DSpark](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4-DSpark), [HF DFlash](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4-DFlash)
- Unsloth GGUF exists. — [unsloth/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF](https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF)

**Gemma 4 26B-A4B**
- 25.2B total, 3.8B active, about 16.9GB at Q4_K_M. Listed as an MoE option; no speed figure given. — [OpenClaw DC](https://openclawdc.com/blog/best-local-llm-rtx-5090/)
- No AA score found in my sources.

**Fits in VRAM only at very low bit-width (about 119-122B total)**
- **Mistral Small 4, 119B-A6B** (2026-03-16, before the window): about 30GB at IQ3_XS, about 50-65 tok/s [estimate].
- **Qwen3.5-122B-A10B**: about 30GB at IQ2_XXS.
- Both from [OpenClaw DC](https://openclawdc.com/blog/best-local-llm-rtx-5090/). No quality data at these bit-widths.

**VRAM + RAM offload tier (100B-350B)**

**Qwen3.8-Flash-Next** (Hugging Face card citation dated August 2026; community expected release around 2026-08-26)
- Parameters: **125B total, 6B active**, plus a 51B n-gram embedding and a 4B MTP module. Safetensors total is 180B.
- Architecture: 48 layers, 512 experts, 10 routed + 1 shared expert per token. Hybrid attention: Gated DeltaNet + Qwen Sparse Attention. One MTP layer trained for multi-step prediction. Includes a vision encoder.
- Context: **262,144 native**, 1M with YaRN.
- License: **"qwen-community-1.0"**. This is not Apache-2.0; check its terms.
- Benchmarks [vendor]:
  - SWE-bench Pro **62.5**, run with the Claude Code harness (Qwen3.8-27B 61.7; DeepSeek-V4-Flash-0731 56.0; Claude Opus 4.6 Max 53.4).
  - SWE-bench Multilingual 81.0.
  - DeepSWE 1.1: 58.7.
  - Toolathlon Verified 73.5.
  - LiveCodeBench v6: 91.9.
  - GPQA Diamond 91.7.
  - HLE 35.9.
  - No SWE-bench Verified, Terminal-Bench, BFCL or tau-bench on the card.
- Engines: official recipes for SGLang, vLLM and TokenSpeed. **KTransformers is "recommended for production"**. llama.cpp is supported only through community quants (over 700 listed).
- Source: [HF Qwen/Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)
- A review notes that every published number comes from Alibaba. — [eesel.ai review](https://www.eesel.ai/blog/qwen38-flash-next-review)
- Architecture paper: [arXiv 2608.30320](https://arxiv.org/pdf/2608.30320)

**GLM-5.3-Flash** (Z.ai, about 2026-08-26)
- 320B total (the Hugging Face sidebar shows 321B), 18B active. Natively multimodal. Context about 1M.
- License: **MIT**.
- Native FP8 checkpoint is about 306-331GB; sources conflict. Day-one support in vLLM and SGLang.
- Mostly secondary sources; I did not reach the official card. — [NYU Shanghai RITS](https://rits.shanghai.nyu.edu/ai/glm-5-3-flash-320b-multimodal-moe/), [Local AI Zone deep dive](https://local-ai-zone.github.io/blog/glm-5-3-flash-deep-dive.html), [aiintelreport](https://aiintelreport.com/enterprise-ai/zai-releases-glm-5-3-flash-open-weights)

**DeepSeek V4 Flash (0731)**
- 284B total, 13B active. 43 layers, 256 routed experts, 6 per token + 1 shared. License **MIT** (from the DeepSeek model card as cited).
- **DeepSeek V4.1 Flash** was released on Hugging Face on **2026-10-17**. Its original weights are about 510GB.
- Source: [OpenClaw DC, 2026-11-08](https://openclawdc.com/blog/can-i-run-deepseek-v4-flash-on-64gb-ram/)

**Llama 4 Scout (109B-A17B)**: still listed by older guides at about 95 tok/s Q4 on a 5090 [community]. It is from 2025 and is effectively superseded. — [InsiderLLM](https://insiderllm.com/guides/rtx-5090-local-ai-benchmarks/); [compute-market (stale)](https://www.compute-market.com/blog/best-local-llm-rtx-50-series-2026)

### Inferences
- **For opencode-style agentic coding fully on GPU**, Qwen3.6-35B-A3B Q4/Q5/Q6 is the default pick. It has the highest independent AA index of the small MoEs, the highest SWE and Terminal-Bench scores in the vendor tables, a mature GGUF/MTP ecosystem, and about 110-230 tok/s.
- **Laguna XS 2.1** is the alternative coding specialist. Its native NVFP4 checkpoint makes it a natural vLLM-on-Blackwell candidate.
- **Nemotron 3.5 Lightning** is the pick for maximum speed and 1M context. It is weaker on reasoning.
- **Qwen3.8-Flash-Next** is the only model in the window whose vendor coding scores clearly beat the small MoEs and the dense Qwen3.8-27B while staying offloadable on one 5090 + 128GB RAM. It is the "big local" candidate. Its license ("qwen-community-1.0") and the lack of independent benchmarks are open questions.
- GLM-5.3-Flash and DeepSeek V4/V4.1 Flash are realistic only with at least 128GB, and preferably 192-256GB, RAM at 2-3 bit, or with specialised forks (see section 2).

### Gaps
- I found no Artificial Analysis or other independent scores for Qwen3.8-Flash-Next, Laguna XS 2.1, GLM-5.3-Flash, DeepSeek V4.1 Flash, Gemma 4 26B-A4B or Mistral Small 4.
- I found no BFCL or tau-bench figures for any of these models.
- I did not check Kimi, MiniMax, Ling/Ring, ERNIE or Hunyuan releases in June to November 2026 (tool-call budget). If those labs released small MoEs, they are not covered here.
- I could not reach the official GLM-5.3-Flash card. Its specs come from secondary blogs.
- I did not confirm the exact Qwen3.8-Flash-Next release date from a Qwen blog. The card's citation says August 2026.

## 2. Measured tok/s on a 5090 (or proxy), fully on GPU vs with expert offload; RAM needs and realistic decode for 100B-250B MoEs

### Takeaway
- **Fully on GPU**, about-3B-active MoEs decode at about 110-235 tok/s on a 5090 in llama.cpp, depending on context.
- **With experts in system RAM**, a 125B-A6B model decodes at about 30 tok/s with the default `--fit` layout. With llama.cpp's new MoE expert GPU cache (PR #29887, merged 2026-10-07) and all experts on CPU, it reaches about **55-68 tok/s**.
- **gpt-oss-120b** with `--n-cpu-moe` reaches about 30 tok/s.
- **280-320B MoEs** at about 2-bit on 64-128GB RAM land at about 10-40 tok/s, depending on how much stays on the GPU and on drafting.

### Cited Findings

**Fully on GPU (llama.cpp, Q4_K_M, community numbers)**

| Model | Context | 5090 decode | 4090 decode |
|---|---|---|---|
| Qwen3.6-35B-A3B | 2K/4K | ~234 tok/s | ~180 tok/s |
| Qwen3.6-35B-A3B | 32K | ~111 tok/s | ~75 tok/s |
| Llama 4 Scout Q4 | 8K | ~84 tok/s | ~57 tok/s |

Source: [InsiderLLM](https://insiderllm.com/guides/rtx-5090-local-ai-benchmarks/)

**llama.cpp expert offload and the new expert cache**
- Flags:
  - `--n-cpu-moe N` / `-ncmoe` keeps the expert weights of the first N layers in RAM.
  - `--cpu-moe` / `-cmoe` keeps all experts in RAM.
  - `-ot` overrides tensor placement by regex.
  - `--fit` (on by default) auto-fits to device memory.
  - **New `--moe-cache-mib N`**: a GPU LRU cache for RAM-resident experts. It works only for batches of 32 tokens or fewer.
  - Source: PR #29887 (merged 2026-10-07; multi-GPU follow-up PR #30112) — [Developers Digest, 2026-10-09](https://www.developersdigest.tech/blog/llama-cpp-moe-offload-n-cpu-moe-vs-moe-cache-2026); [PR #29887](https://github.com/ggml-org/llama.cpp/pull/29887)
- PR author's numbers [community/PR]. Setup: **Qwen3.8-Flash-Next Q4_0**, 93.7 GiB total of which 65.4 GiB is experts; EPYC 7742 with 16 threads; PCIe 4.0 x16.

| Config | 5090 decode | Speedup vs `--fit` | Cache hit rate | 4090 decode (same config) |
|---|---|---|---|---|
| `--fit` | 30.8 tok/s | 1.0x | – | 25.0 |
| `--fit --moe-cache-mib 6544` | 54.5 tok/s | 1.77x | 77% | 39.4 |
| **`-cmoe --moe-cache-mib 19000`** | **67.8 tok/s** | **2.20x** | **89%** | 40.7 (with an 11000 MiB cache) |

- Caveats on the cache:
  - Prompt processing can drop. On 2x4090 with `-cmoe`, prompt processing went 440 to 321 tok/s (0.73x).
  - On an RTX 3090 it gained only 1-5% over a tuned `--n-cpu-moe 44`.
  - One post-merge report on GLM-5.3-Flash with 2 GPUs saw decode *fall* from about 33 to 16 tok/s, at a 43.5% hit rate.
  - Source: [Developers Digest](https://www.developersdigest.tech/blog/llama-cpp-moe-offload-n-cpu-moe-vs-moe-cache-2026)
- Georgi Gerganov's posted 5090 preset: `cmoe=1`, `moe-cache-mib=16384`, ctx 131072, q8_0 KV, batch/ubatch 4096. — same source
- Another RTX 5090 owner with **64 GiB DDR5-6200** reported about 500 tok/s prefill and 40-60 tok/s decode on the same config. — same source
- A 5060 Ti 16GB with 62GB RAM ran a Qwen3.8-Flash-Next UD-IQ3_XXS file (78GB) at 14.95 tok/s, or 19.26 tok/s with an 8000 MiB cache. This shows a 78GB file is usable with 62GB RAM + 16GB VRAM. — same source
- A `--n-cpu-moe` sweep reported on a 5090 (model not clearly stated): 54 tok/s at N=20, 64.5 at N=16, 69.4 at N=12. Going one step below 12 spilled VRAM and collapsed to 27.5 tok/s. — [search summary of OpenClaw DC / gpuwerk guides](https://openclawdc.com/blog/llama-cpp-moe-offload-flags-explained/)

**gpt-oss-120b**
- About 30 tok/s on a 5090 with `--n-cpu-moe 21`, and about 22 tok/s on a 4090 with `--n-cpu-moe 28`. These are attributed to an August 2025 llama.cpp guide, so they may predate current builds. — [gpuwerk](https://gpuwerk.com/blog/moe-cpu-offload-llama-cpp/)

**DeepSeek V4 Flash (284B-A13B)**

GGUF sizes [Unsloth, per HF file lists]:

| Quant | Size |
|---|---|
| UD-IQ1_S | 76.9 GiB |
| UD-IQ1_M | 80.9 GiB |
| UD-IQ2_XXS | 84.6 GiB |
| UD-Q2_K_XL | 90.2 GiB |

Measured speeds [author-reported]:
- Stock UD-IQ1_S on CPU only (64GB DDR5): 5.9 tok/s.
- Patched "llama-modchip" 1.71-bpw (56.6 GiB) on CPU only: 9-10 tok/s, or 11.5-14.7 tok/s with an n-gram drafter.
- V4.1 Flash on Promethevs (64GB DDR4 + RTX 3060 + about 1.1TB NVMe): 4.4-7.4 tok/s.
- Source: [OpenClaw DC, 2026-11-08](https://openclawdc.com/blog/can-i-run-deepseek-v4-flash-on-64gb-ram/)

Other reports [community, single-author, not reproduced]:
- RTX 5090 host, stock llama.cpp with experts on CPU, 2-bit: about 10-11 tok/s; about 58-68 tok/s with a draft model.
- 32GB Radeon + 96GB RAM, UD-IQ1_M: 40.6 tok/s.
- 2x RTX PRO 6000 (192GB VRAM), all on GPU: about 36 tok/s.
- Sources: [runyard](https://www.runyard.dev/blog/how-to-run-deepseek-v4-flash-locally), [modemguides](https://www.modemguides.com/blogs/ai-infrastructure/run-deepseek-v4-1-flash-locally-hardware-reality-check), [aimastery](https://www.aimastery.page/guides/run-deepseek-v4-flash-locally-llamacpp)

**GLM-5.3-Flash**: about 97 GiB (99,648 MiB) of host-resident experts in the 2-GPU report (quant not stated). — [Developers Digest](https://www.developersdigest.tech/blog/llama-cpp-moe-offload-n-cpu-moe-vs-moe-cache-2026)

**KTransformers**: Qwen's card recommends it for Qwen3.8-Flash-Next production use. — [HF card](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)

### Inferences
- **RAM sizing rule of thumb** (from the data above):
  - RAM needed ≈ the GGUF's expert bytes + about 8-16GB for the OS and runtime. The non-expert tensors, KV cache and expert cache go in the 32GB VRAM.
  - **125B-A6B at Q4 (about 94 GiB):** 128GB RAM is comfortable. 96GB is the practical minimum. 64GB works only at IQ3 or below, and is tight.
  - **284B-A13B or 320B-A18B at 2-bit (about 80-100 GiB):** 128GB minimum.
  - **The same at about 4-bit:** roughly 160-190GB, so 192-256GB RAM. This size is my arithmetic (284B × ~4.5 bits ÷ 8 ≈ 160GB), not a published file size.
- **Realistic decode on a 5090 with 128GB DDR5:**
  - 125B-A6B: about 30 tok/s untuned, about 50-68 tok/s with `-cmoe --moe-cache-mib ~16-19GB`.
  - 280-320B, 13-18B active: about 10-20 tok/s without drafting.
  - Lower-active models win disproportionately because dual-channel DDR5 at about 90-100 GB/s caps the CPU-side expert reads.
- On a single 5090, the expert cache matters most for chat and short agent turns. For long-prompt agent loops (every opencode turn re-prefills), the prompt-processing regression with `-cmoe` matters. A `--fit` + small-cache layout keeps about 91% of prompt speed.

### Gaps
- I found no independent, controlled 5090 benchmark of gpt-oss-120b, GLM-5.3-Flash or Qwen3.8-Flash-Next with current (post-October 2026) llama.cpp, apart from the PR author's numbers.
- I found no KTransformers 5090 numbers for any 2026 model. I did not reach the KTransformers docs.
- The RAM size on the PR author's EPYC box is not stated.

## 3. Is gpt-oss-20b still relevant or superseded?

### Takeaway
It is mostly superseded on capability but still useful as a small, fast, MXFP4-native baseline. OpenAI has announced no gpt-oss successor. Its bigger sibling, gpt-oss-120b, scores **24** on the AA Index, versus **32** for Qwen3.6-35B-A3B. gpt-oss-20b scores lower still.

### Cited Findings
- gpt-oss was released 2025-08-05. A June 2026 analysis says no successor base model has been announced. Only gpt-oss-safeguard-20b/120b fine-tunes followed (2025-10-29, Apache-2.0). OpenAI's 2026 flagships (GPT-5.4/5.5) are closed. — [frankx.ai](https://www.frankx.ai/blog/gpt-oss-analysis-2026); [OpenAI gpt-oss-safeguard](https://openai.com/index/introducing-gpt-oss-safeguard/); [OpenAI help](https://help.openai.com/en/articles/11870455-openai-open-weight-models-gpt-oss)
- AA Intelligence Index 24 for gpt-oss-120b, equal to Nemotron 3.5 Lightning (3.6B active) and below Qwen3.6-35B-A3B (32). [independent] — [Artificial Analysis](https://artificialanalysis.ai/articles/nemotron-3-5-lightning-launch)
- gpt-oss-20b in MXFP4 is about 14GB (13.8GB Ollama build), with about 70-85 tok/s on a 5090 [estimate]. Ollama has no Q8 tag. — [OpenClaw DC](https://openclawdc.com/blog/best-local-llm-rtx-5090/)

### Inferences
- Use gpt-oss-20b only for these purposes:
  - Leaving VRAM free for other work.
  - A known-good MXFP4 / harmony tool-calling baseline.
- Qwen3.6-35B-A3B, Laguna XS 2.1 and Nemotron 3.5 Lightning all fit in 32GB with much more context headroom and better scores.
- AGENTS.md's queued "gpt-oss:20b as local Flash" idea is probably obsolete.

### Gaps
- I found no current AA index value for gpt-oss-20b specifically in my sources.
- I found no 2026-measured 5090 tok/s for gpt-oss-20b.

## 4. State of the art for quantization formats on Blackwell: quality loss and engine support

### Takeaway
- **NVFP4 is now a first-class format on Blackwell in both vLLM and llama.cpp.** It gives about 40-54% faster *prefill* than Q4_K_M on a 5090 at roughly equal quality and size. Decode speed is about the same, because decode is bandwidth-bound.
- **Labs now ship NVFP4 checkpoints directly:** NVIDIA Nemotron 3.5 Lightning, Poolside Laguna XS 2.1, and nvidia/Qwen3.8-27B-NVFP4.
- **EXL3 (ExLlamaV3)** shows the best quality per GB in the available KLD comparisons, beating both Q4_K_M and NVFP4.
- GGUF K-quants and unsloth UD quants remain the default for offload, because only llama.cpp-family engines do flexible CPU expert offload.
- Ternary formats such as PrismML PQ2_0 need forked runtimes.

### Cited Findings

**NVFP4 support and speed in llama.cpp**
- llama.cpp gained NVFP4 tensor-core matmul for sm_120 around late April 2026 (build b8967). Ampere and Ada get only the memory savings. — [InsiderLLM](https://insiderllm.com/guides/rtx-5090-local-ai-benchmarks/)
- Prefill on an RTX 5090, Qwen3.8-27B, 16K prompt, `llama-bench -fa on -ub 2048`. Numbers from the PRs as cited:

| Format | Prefill |
|---|---|
| Q4_K_M | 3,791 tok/s |
| NVFP4 (master) | 5,314 tok/s (+40%) |
| NVFP4 (open PR #31296, fused kernels) | 5,833 tok/s (+54%) |

  Source: [OpenClaw DC NVFP4 vs Q4_K_M, 2026-10-30](https://openclawdc.com/blog/nvfp4-vs-q4-k-m/)
- Engine notes from the same article:
  - Decode is not measured head-to-head; the article estimates it within a few percent.
  - On Blackwell, llama.cpp runs NVFP4 as W4A4; older NVIDIA cards run it as W4A8.
  - Metal rejects NVFP4.
  - **`llama-quantize` has no NVFP4 type**, so you must download pre-made NVFP4 GGUFs.
  - vLLM loads NVFP4 safetensors natively on Blackwell.
- File sizes for Qwen3.8-27B:

| File | Size |
|---|---|
| Unsloth UD-Q4_K_M | 15.33 GiB |
| NVFP4+MTP GGUF | 15.95 GiB |
| NVFP4 COMPACT-LOW | 14.12 GiB |
| nvidia NVFP4 safetensors | 20.42 GiB (NVFP4 MLP + FP8 attention) |

  NVFP4 is 4.5 bpw. — same source

**NVFP4 quality**
- NVIDIA's own card for Qwen3.8-27B-NVFP4 vs BF16 [vendor]:

| Benchmark | NVFP4 | BF16 |
|---|---|---|
| GPQA Diamond | 88.01 | 88.92 |
| Terminal-Bench | 74.02 | 75.56 |
| IFBench | 78.93 | 80.07 |

  A loss of about 1-1.5 points. — [OpenClaw DC](https://openclawdc.com/blog/nvfp4-vs-q4-k-m/)
- A community WikiText-2 test found an iMatrix NVFP4 hybrid at 6.1197 PPL vs Q4_1 at 6.1127, effectively a tie. — same source
- A Hugging Face community "NVFP4 Shootout" on Qwen3.8-27B: the Unsloth NVFP4 build scored KLD-text 0.0475, KLD-code 0.0197, PPL-wiki 8.131. A cyankiwi AWQ INT4 build led on KLD-text, so the ranking depends on the subset. — [HF discussion #192](https://huggingface.co/Qwen/Qwen3.8-27B/discussions/192)
- AA measured Nemotron 3.5 Lightning in NVFP4 with "minimal degradation" (Index 24). [independent] — [Artificial Analysis](https://artificialanalysis.ai/articles/nemotron-3-5-lightning-launch)

**EXL3 vs others**
- EXL3 4.0 bpw: mean KLD 0.0248 at 5.79 GiB, vs GGUF Q4_K_M at 0.0398 and 6.62 GiB (base model unstated; the EXL3 size excludes embeddings). — [Atomic Chat EXL3 vs GGUF](https://atomic.chat/blog/guides/exl3-vs-gguf)
- Second-hand teacher-logit panel on GLM-5.3-Flash. Unverified. — [X post](https://x.com/yume_arasaki/status/2094930806984888768)

| Format | KLD (nats) |
|---|---|
| Official FP8 | 0.0206 |
| EXL3 4bpw | 0.0246 |
| NVFP4 | 0.0605 |

**Vendor-shipped checkpoint formats**
- Laguna XS 2.1: BF16, FP8, NVFP4, INT4. — [Poolside](https://poolside.ai/blog/introducing-laguna-xs-2-1)
- Nemotron 3.5 Lightning: NVFP4 + BF16. — [HF](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4)
- gpt-oss: MXFP4 native. — [OpenClaw DC](https://openclawdc.com/blog/best-local-llm-rtx-5090/)
- Qwen3.8-Flash-Next: an FP8 checkpoint is referenced. — [HF](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)
- GLM-5.3-Flash: native FP8. — [Local AI Zone](https://local-ai-zone.github.io/blog/glm-5-3-flash-deep-dive.html)

**Low-bit GGUF and ternary**
- Unsloth UD-IQ1/IQ2/Q2_K_XL quants are the standard way to fit 280B+ MoEs into 64-128GB RAM (sizes in section 2). Quality at these bit-widths is unmeasured in my sources.
- Custom 1.71-bpw formats (llama-modchip) and GSQ-RCO 2-bit (ISTA-DASLab, runs in the Strata engine) **cannot be loaded by stock llama.cpp, Ollama or LM Studio** ("unknown tensor type 40"). — [OpenClaw DC](https://openclawdc.com/blog/can-i-run-deepseek-v4-flash-on-64gb-ram/)
- Ternary PrismML Bonsai PQ2_0/PTQ1_0 also needs the PrismML llama.cpp fork. Stock llama.cpp rejects these types and silently mis-loads Q2_0. Local measurement on this machine: Ternary-Bonsai-2-27B PQ2_0 (6.71GB) runs at about 121-130 tok/s decode on the 5090. Bonsai-2 is a *dense* 27B derivative, not an MoE. — local `C:\Dev\local-llm\AGENTS.md` (first-hand, 2026-09-18)

### Inferences
**Practical format matrix for a 5090:**

| Situation | Format | Why |
|---|---|---|
| Model fits in VRAM, llama.cpp / opencode | UD-Q4_K_M to Q6_K GGUF, or an NVFP4 GGUF if one exists | NVFP4 roughly equals Q4 quality and gives +40-54% prefill, which matters for agentic long prompts |
| Model fits in VRAM, vLLM/SGLang | Vendor NVFP4 or FP8 safetensors | Laguna, Nemotron and Qwen3.8-27B ship these |
| Best quality per GB, exllama ecosystem | EXL3 | Best KLD per GB in the available comparisons |
| MoE larger than VRAM | GGUF (UD-Q4_K_XL / Q4_0 / IQ3 / IQ2) with `-cmoe` / `--n-cpu-moe` + `--moe-cache-mib` | Only llama.cpp-family engines (and KTransformers) do flexible expert offload; vLLM/EXL3 essentially require weights in VRAM |

- Treat NVFP4 quality as "Q4-class". Do not treat it as near-lossless. The one GLM KLD panel shows NVFP4 worse than EXL3 4bpw.
- Prefer vendor-calibrated NVFP4 (mixed NVFP4-MLP + FP8-attention) over naive conversions.

### Gaps
- I found no like-for-like KLD study of NVFP4 vs UD-Q4_K_XL vs EXL3 vs AWQ on the *same MoE* model.
- I found no measured MXFP4-vs-NVFP4 quality or speed on a 5090.
- ExLlamaV3 MoE support and speed on the 5090 are not verified in my sources.
- AWQ/GPTQ appear only as the cyankiwi AWQ INT4 build; there is no broader 2026 data.
- I found no published quality evaluation of ternary MoEs. BitNet MoE releases were not found.

## 5. Speculative decoding: MTP heads, EAGLE-3 or DSpark/DFlash drafters, small draft models, and real speedups on consumer GPUs

### Takeaway
- llama.cpp merged native MTP in May 2026.
- MTP gives about **1.2-1.5x** on small MoEs and about **1.7-1.9x** on dense 27B models on consumer GPUs. Some configurations regress.
- Qwen3.8-Flash-Next ships an MTP module, and a November 2026 test reports 33-72% faster generation with it.
- NVIDIA ships DSpark/DFlash drafters for Nemotron 3.5 Lightning.
- With CPU-offloaded giant MoEs, drafting can multiply throughput: DeepSeek V4 Flash went from about 10 to about 60 tok/s with a draft model [community].

### Cited Findings

**llama.cpp MTP**
- PR #22673 merged MTP on 2026-05-16 as a beta, enabled with `--mtp` (later `--spec-type draft-mtp`).
- Follow-up PR #23287 (2026-05-20) moved draft sampling to the backend (+4-8%). PR #23461 (2026-05-21) fixed a memory leak.
- Source: [LLMRequirements news](https://llmrequirements.com/news/2026-05-17-llama-cpp-mtp-merged); [Startup Fortune leak fix](https://startupfortune.com/llamacpp-mtp-leak-fix-stabilizes-local-ai-agents/)

**Measured MTP speedups on Qwen3.6-35B-A3B and similar [community]**

| GPU | Setup | Without MTP | With MTP | Speedup |
|---|---|---|---|---|
| RTX PRO 6000 | Qwen3.6-35B-A3B Q8_0 | 193.4 tok/s | 225.5 tok/s | 1.17x |
| RTX 5060 Ti 16GB | Qwen3.6-35B-A3B | 98 tok/s | 144 tok/s | 1.47x |
| RTX PRO 24GB | MoE MXFP4, n-max 2 | 91 tok/s | 111 tok/s | ~1.22x |

Sources: [Jarvislabs](https://jarvislabs.ai/blog/qwen36-mtp-llamacpp-rtxpro6000); [njannasch.dev](https://njannasch.dev/blog/mtp-speculative-decoding-qwen-3-6-5060ti/); MXFP4 figure from a LinkedIn comment cited in search results

**Dense models and caveats**
- A 27B dense model gains about 1.7-1.9x (RTX 3090: 38 to 65 tok/s). — [cloudmagazin](https://www.cloudmagazin.com/en/2026/05/27/llama-cpp-mtp-support-27b-modelle-1-7x-schneller-consumer/)
- Conflicting reports:
  - One setup saw dense *slow down* 42% with MTP.
  - Combining the PR #21344 MoE kernels with MTP was slower. — [sleepingrobots](https://sleepingrobots.com/dreams/pr21344-moe-kernels-strix-halo/)

**Qwen3.8-Flash-Next MTP**
- A November 2026 test reported 33-72% faster generation with MTP, on an RTX laptop and an M5 Max. This comes from the search summary; I did not fetch the primary page.
- The model card describes one MTP layer "trained with multi-steps" but gives no speculative-decoding setup. — [HF](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)

**Nemotron 3.5 Lightning drafters**
- Separate DSpark and DFlash NVFP4 drafter checkpoints are intended for DSpark-assisted serving. — [HF DSpark](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4-DSpark); [NVIDIA Dynamo recipe](https://docs.nvidia.com/dynamo/dev/recipes/nemotron-3-5-lightning)

**Drafting with offloaded giant MoEs**
- llama.cpp has a flag `-ncmoed 0` to keep a draft model's experts on GPU while the target's experts sit in RAM. — [Developers Digest](https://www.developersdigest.tech/blog/llama-cpp-moe-offload-n-cpu-moe-vs-moe-cache-2026)
- DeepSeek V4 Flash on a 5090 host with experts on CPU: about 10-11 tok/s, or 58-68 tok/s with a draft model [community, single author]. — [search summary; see runyard](https://www.runyard.dev/blog/how-to-run-deepseek-v4-flash-locally)
- An n-gram drafter on CPU-only V4 Flash: 9-10 to 11.5-14.7 tok/s. — [OpenClaw DC](https://openclawdc.com/blog/can-i-run-deepseek-v4-flash-on-64gb-ram/)
- Local note: no Bonsai-2 dspark drafter exists (`AGENTS.md`). NInfer with MTP-3 on stock Qwen3.8-27B NVFP4 measured 193 tok/s decode at 69% acceptance on this 5090 (local, 2026-09-18).

### Inferences
- For an all-VRAM 3B-active MoE, MTP is a modest win (about 1.2-1.5x) because the model is already fast. Enable it, but benchmark it.
- The biggest relative wins from speculation are:
  - Dense models.
  - Bandwidth-starved offloaded MoEs, where a GPU-resident drafter or MTP head amortizes the slow CPU expert reads across several accepted tokens.
- Measure acceptance rate on real opencode traffic. Code edits favour n-gram drafters.

### Gaps
- I found no EAGLE-3 drafter releases for the 2026 MoEs above.
- I found no measured DSpark/DFlash speedup on a consumer RTX 5090.
- I could not verify the 58-68 tok/s DeepSeek-with-draft figure against a primary source.
- I found no MTP figures for Laguna XS 2.1 or GLM-5.3-Flash.
