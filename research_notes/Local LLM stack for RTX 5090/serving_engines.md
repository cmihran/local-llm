# Local LLM serving engines for a single RTX 5090 (sm_120), Windows 11 + WSL2, as of 2026-11-25

Researcher notes. Scope: single-user, single-GPU interactive and agentic use. I made about 19 search and fetch calls, so engines in the long tail (KTransformers, MLC-LLM, llamafile, Jan, NIM / TensorRT for RTX) got shallow coverage and are listed under Gaps. GitHub release pages often show "25 Nov" with no year; I treat those dates as 2026 only where asset timestamps or adjacent sources confirm it. Many hits were secondary blogs or aggregators of uneven quality, and I flag those inline.

Local ground truth from this machine is in `C:\Dev\local-llm\AGENTS.md`, cited below as [AGENTS.md](file:///C:/Dev/local-llm/AGENTS.md). It records the user's own 2026-09-18 measurements on this exact 5090: PrismML llama.cpp fork, Ollama, and NInfer under WSL2.

## 1. Current status and latest releases per engine

### Takeaway
Three engines are actively shipping on a near-daily or weekly cadence: llama.cpp (b127xx, daily builds with native Windows CUDA 13.5 binaries), vLLM (v0.34.0, 16 Nov 2026, CUDA 13.0 only, Linux) and Ollama (v0.40.18, 24 Nov 2026). SGLang (0.5.22/0.5.23), LM Studio (0.4.28) and Lemonade (v2026.47.1) are also current. NInfer is active (about 3.4k stars, 1,691 commits) and has not been superseded, but it is Linux-only and has no tagged releases. TensorRT-LLM's Windows support is deprecated.

### Cited Findings
**llama.cpp**
- Latest builds b12709 to b12728 are all dated 25 Nov, including b12720 "Inkling 2 DSpark support" and b12719, a CUDA integer-overflow fix in MMVF. — [llama.cpp releases](https://github.com/ggml-org/llama.cpp/releases)
- Each build ships Windows x64 assets for CUDA 12.4 and CUDA 13.5 (each with a separate cudart DLL zip), plus Vulkan, SYCL, OpenVINO 2026.4.1 and ROCm 10.0. Native Windows is therefore first-class. — [llama.cpp releases](https://github.com/ggml-org/llama.cpp/releases)
- MTP speculative decoding is in mainline. The official docs list the speculative type `draft-mtp` ("Use Multi Token Prediction (MTP) heads from the main model"). — [llama.cpp docs/speculative.md](https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md)
- A blog claims MTP landed via PR #22673, merged 16 May 2026. I did not verify this against the PR. Earlier tutorials use `--spec-type mtp`, and the current flag is `--spec-type draft-mtp` with `--spec-draft-n-max` and `--spec-draft-p-min`. — [saram.io blog](https://saram.io/blog/mtp-multi-token-prediction-local-llm-inference-2026/), [ramgpt](https://ramgpt.org/articles/llama-cpp-mtp-support-draft-mtp/), [HF Qwen3.8-27B discussion #132](https://huggingface.co/Qwen/Qwen3.8-27B/discussions/132)
- The user's local install is the PrismML fork (`prism-b10685-7dffb15`, 2026-09), which is about 2,000 builds behind upstream b12728. Stock llama.cpp rejects the PQ2_0 and PTQ1_0 ternary types. — [AGENTS.md](file:///C:/Dev/local-llm/AGENTS.md), [llama.cpp releases](https://github.com/ggml-org/llama.cpp/releases)

**Ollama**
- v0.40.18 (24 Nov) bumps bundled llama.cpp to b12651, drops JetPack 5 and speeds up Inkling 2 on Metal. — [Ollama releases](https://github.com/ollama/ollama/releases)
- v0.40.17 (10 Nov): API tool definitions keep JSON Schema keywords that were previously stripped silently; disabling thinking maps to the model's lowest reasoning level; Apple silicon serves concurrent requests. — [Ollama releases](https://github.com/ollama/ollama/releases)
- v0.40.16 (9 Nov): `/v1/responses` honors `truncation` and "no longer truncates silently by default"; adds CUDA 13.5 for Windows on ARM. — [Ollama releases](https://github.com/ollama/ollama/releases)
- v0.40.14 (3 Nov): "OpenAI-compatible endpoints keep a model's packaged sampler defaults instead of forcing 1.0." — [Ollama releases](https://github.com/ollama/ollama/releases)
- Speculative decoding in Ollama uses DFlash/DFlash2 draft models: Nemotron 3.5 Bolt in v0.40.10, DFlash2 on MLX in v0.40.12. The release notes do not mention MTP. — [Ollama releases](https://github.com/ollama/ollama/releases)
- Most recent Ollama engine work is MLX and Apple silicon. The notes I found had nothing Blackwell- or CUDA-x86-specific in Nov 2026. — [Ollama releases](https://github.com/ollama/ollama/releases)
- Local experience on this machine: Ollama truncated server-side past 32k and Qwen 500-looped ("no user query found in messages"), so Ollama models are pinned at 32k in opencode. — [AGENTS.md](file:///C:/Dev/local-llm/AGENTS.md)

**LM Studio**
- The changelog lists 0.4.28 dated 31 Oct 2026. 0.4.0 added parallel requests with continuous batching, a headless daemon and llama.cpp engine 2.0.0. MTP speculative decoding went stable in 0.4.14. CUDA tensor parallelism arrived in 0.4.15. 0.4.22 added MTP assistant drafters (needs llama.cpp engine ≥2.29.1). 0.4.26 added CUDA 13 on Windows ARM. — [LM Studio changelog](https://lmstudio.ai/changelog/lmstudio), [LM Studio 0.4.0 blog](https://lmstudio.ai/blog/0.4.0) (version and date details came via a search summary; one guide says 0.4.23 is current, which is likely stale)
- LM Studio has a gpt-oss Harmony parser bug: the tool call succeeds, then generation crashes because the parser "expected a message marker and found a function recipient". — [lmstudio-js issue #493](https://github.com/lmstudio-ai/lmstudio-js/issues/493)

**vLLM**
- v0.34.0 (16 Nov, latest): default wheel and image target CUDA 13.0; suffix decoding on Model Runner V2; plugin API for custom speculators; default `--block-size` changes from 16 to 64; Ripple tool and reasoning parsers. — [vLLM releases](https://github.com/vllm-project/vllm/releases)
- v0.33.0 (2 Nov): drops CUDA 12.9 (wheels are CUDA 13.0 only); PyTorch 2.14.0; XPress refiner for DFlash/DSpark drafters; Medusa and MLP speculator removed; prefix-cache lookahead hashes for EAGLE/MTP on by default. — [vLLM releases](https://github.com/vllm-project/vllm/releases)
- v0.32.0 (18 Oct): NVFP4 KV cache with XQA decode on SM12x; a generic `--tool-call-parser hf` that reads the checkpoint's `response_template`. — [vLLM releases](https://github.com/vllm-project/vllm/releases)
- I found no native-Windows mention. Use WSL2 or Docker. — [vLLM releases](https://github.com/vllm-project/vllm/releases)

**SGLang**
- 0.5.20 (18 Sep 2026) retired the CUDA 12 lane; 0.5.22 (19 Oct 2026) followed. The same article's FAQ calls 0.5.23 current as of Nov 2026, so it contradicts itself. — [eurokommerz SM120 article, updated 12 Nov 2026](https://eurokommerz.at/blog/blackwell-rtx-sm120-software-support/)

**ExLlamaV3 + TabbyAPI**
- Version reports conflict. One blog says ExLlamaV3 v1.6.6 is dated 31 Oct 2026 and that TabbyAPI removed its ExLlamaV2 backend on 14 Jul 2026. Another says TabbyAPI has no tagged releases (rolling main) and names exllamav3 1.4.6 (2 Sep 2026, PyPI). Both are informal blogs and unverified. — [dev.to ExLlamaV3/TabbyAPI](https://dev.to/private_localai/exllamav3-and-tabbyapi-the-pair-that-ships-today-and-what-it-asks-of-your-hardware-90p), [aicoderscope TabbyAPI 2026](https://aicoderscope.com/blog/tabbyapi-cline-continue-aider-local-backend-2026/)
- TabbyAPI's README says tool calling was "revamped" and "no longer relies on modified Jinja templates". Tool calling engages only when you name a matching format. — [tabbyAPI fork README](https://github.com/ethanj801/tabbyAPI), [bestllmfor TabbyAPI guide](https://bestllmfor.com/guides/tabbyapi-self-hosted-openai-api/)

**TensorRT-LLM / TensorRT for RTX / NIM**
- TensorRT-LLM 1.2.1 (20 Apr 2026, stable) and 1.4.0rc1 (19 Oct 2026). Its quantization matrix sm120 row supports NVFP4, MXFP4 and FP8 per-tensor, but not FP8 block scaling or NVFP4 KV. — [eurokommerz SM120 article](https://eurokommerz.at/blog/blackwell-rtx-sm120-software-support/)
- TensorRT-LLM release notes: Windows platform support has been deprecated since v0.18.0 and "will be completely removed". For GeForce RTX 50 the notes point to WSL, for limited models. — [TensorRT-LLM release notes](https://nvidia.github.io/TensorRT-LLM/release-notes.html) (via search summary)
- TensorRT-RTX exists as NVIDIA's consumer-RTX offering. I found no 2026 LLM-serving release details for it or for NIM on RTX. — [Wikipedia: TensorRT](https://en.wikipedia.org/wiki/TensorRT)

**NInfer (Neroued/ninfer)**
- Active: about 3.4k stars, 746 forks, 1,691 commits on master, 94 open issues and 47 open PRs, Apache-2.0, no tagged releases. Nothing says it is deprecated or superseded. — [Neroued/ninfer](https://github.com/Neroued/ninfer)
- It has grown beyond Qwen3.5/3.8 27B. It now supports Qwen3.6-27B, Qwen3.8-27B, Qwen3.6-35B-A3B (MoE), Qwen3.8-Flash-Next and GLM-5.3-Flash, on RTX 5090 (`sm_120a`, x86-64) and DGX Spark (`sm_121a`). Linux only; Windows and WSL are not mentioned. — [Neroued/ninfer](https://github.com/Neroued/ninfer)
- `ninfer-serve` exposes OpenAI `/v1/chat/completions`, and the intro also says "Anthropic-compatible APIs". It binds to loopback by default. All model rows claim "tools" and "constrained output", but the README does not document the parser or the `tool_calls` shape. — [Neroued/ninfer](https://github.com/Neroued/ninfer)
- Open issue #214 proposes switching the Qwen3.8 NVFP4 base to `nvidia/Qwen3.8-27B-NVFP4`. I could not confirm whether it was adopted. — [ninfer issue #214](https://github.com/Neroued/ninfer/issues/214)
- Community forks exist, e.g. a V100 port. — [geoffwatts/ninfer-v100](https://github.com/geoffwatts/ninfer-v100)

**Lemonade, KoboldCpp, llamafile, Jan**
- Lemonade v2026.47.1 (18 Nov) ships Windows and macOS packages. Earlier releases were v2026.46.2 (11 Nov) and v2026.45.3 (4 Nov). — [lemonade-sdk releases](https://github.com/lemonade-sdk/lemonade/releases)
- KoboldCpp 1.124.2 is dated 31 Oct or 2 Nov 2026 depending on the source. It added YuE2 music generation, TTS and image models, and stays a single-binary llama.cpp derivative focused on roleplay. — [koboldcpp.dev releases](https://koboldcpp.dev/releases/), [localmodelwatch](https://localmodelwatch.tsuchitsuchi.com/en/engine-koboldcpp-en/) (secondary sites)
- llamafile and Jan: I found no Nov 2026 release info (see Gaps).

### Inferences
- A fresh-start Windows user has two real native options: llama.cpp (llama-server, or LM Studio as a GUI on top of it) and Ollama. Everything with the fastest NVFP4 and MTP paths (vLLM, SGLang, NInfer, TensorRT-LLM) needs WSL2 or Linux.
- The user's PrismML fork is pinned about 2,000 builds behind upstream. It is useful only for ternary Bonsai models. For standard GGUF work, upstream llama.cpp b127xx with the CUDA 13.5 Windows build is the better default.
- NInfer is maintained and growing. The "parked" verdict in AGENTS.md was about opencode tool-call integration, not abandonment, and its model list has expanded since commit f76e19c0.

### Gaps
- KTransformers and MLC-LLM: I made no searches due to budget, so their status is unknown.
- llamafile and Jan: no Nov 2026 release data found.
- I did not check the SGLang GitHub releases page directly. The 0.5.22 vs 0.5.23 conflict is unresolved.
- I found no official TensorRT for RTX or NIM for RTX LLM serving docs.
- I could not access the ExLlamaV3 official release page, so the version conflict (1.4.6 vs 1.6.6) is unresolved.

## 2. Blackwell consumer (sm_120) support: NVFP4/FP8, FlashAttention/FlashInfer, CUDA, Windows

### Takeaway
sm_120 is now mainstream. vLLM and SGLang run NVFP4 weights through FlashInfer CUTLASS/b12x kernels. vLLM 0.32+ has NVFP4 KV cache on SM12x, but its prefill is slower than FP8. CUDA 12.8 is the minimum toolchain; vLLM and SGLang are now CUDA 13.0-only and llama.cpp ships CUDA 13.5 Windows builds. Only the llama.cpp family runs natively on Windows. FP8 KV cache is the safe long-context choice everywhere.

### Cited Findings
- CUDA 12.8 is the first toolkit that compiles for SM_120. CUDA 13.0 pairs with the R580 driver branch. — [eurokommerz](https://eurokommerz.at/blog/blackwell-rtx-sm120-software-support/)
- vLLM per that article (data as of 24 Oct 2026): NVFP4 W4A4 is the default since 0.30.0 (22 Sep 2026); MXFP4 via Triton MoE on SM12x in 0.32.0; FP8 block-scaling SM12x kernel tuned in 0.30.0; NVFP4 KV on SM12x since 0.32.0. FlashInfer 0.7.0.post1 ships in vLLM 0.31.0 and its README lists SM 12.0 and 12.1. — [eurokommerz](https://eurokommerz.at/blog/blackwell-rtx-sm120-software-support/), confirmed by [vLLM releases](https://github.com/vllm-project/vllm/releases) (v0.32.0: NVFP4 KV with XQA decode on SM12x)
- vLLM attention: FA3 is Hopper-only. FA4 is listed from 10.0, and it is unclear whether 12.x is included. A `FLASHINFER_MLA_SPARSE_SM120` backend exists. On sm_120, FlashInfer and FA2 are the practical attention backends. — [eurokommerz](https://eurokommerz.at/blog/blackwell-rtx-sm120-software-support/)
- Older vLLM 0.27.1 shipped an SM120 FP4 GEMM (`flashinfer_b12x`) but left it out of auto-selection, so it needed a one-line local patch (Aug 2026). — [HF discussion #132](https://huggingface.co/Qwen/Qwen3.8-27B/discussions/132)
- vLLM issue #50416: FlashInfer NVFP4 KV-cache causal prefill is about 1.7–1.8x slower than FP8 on SM120. — [vLLM issue #50416](https://github.com/vllm-project/vllm/issues/50416)
- vLLM PR #50288 ("[SM120] Add NVFP4 KV cache support for consumer Blackwell (RTX 5090)") was pending with a maintainer ping on 30 Jul 2026. The 0.32.0 release notes later state NVFP4 KV on SM12x. — [vLLM PR #50288](https://github.com/vllm-project/vllm/pull/50288), [vLLM releases](https://github.com/vllm-project/vllm/releases)
- SGLang: `--fp4-gemm-backend auto` resolves to `flashinfer_cutlass` on SM120. PR #38170 proposes FlashInfer b12x as the default, measuring about 196 vs 173 output tok/s on a 5090. NVFP4 KV on SM12x is "experimental". FP8 block scaling uses a CUTLASS SM120 backend. — [SGLang PR #38170](https://github.com/sgl-project/sglang/pull/38170), [eurokommerz](https://eurokommerz.at/blog/blackwell-rtx-sm120-software-support/)
- The community repo `lna-lab/blackwell-geforce-nvfp4-gemm` provides SM120 patches for vLLM, FlashInfer and CUTLASS, claiming 175 tok/s on Qwen3.6-35B MoE. This shows patching was needed earlier in 2026. — [lna-lab repo](https://github.com/lna-lab/blackwell-geforce-nvfp4-gemm)
- A community gist reports Qwen3.8-27B NVFP4 with a 451K-token KV cache on one 5090 (400 W), patching vLLM to route NVFP4 KV through FlashInfer's FA2 reader on SM120. — [co-l gist](https://gist.github.com/co-l/c2aeaf40b53fcacfe9dd3293be75f23a)
- vLLM 0.33.0+ wheels and images are CUDA 13.0 only. The SGLang CUDA 12 lane was retired in 0.5.20. — [vLLM releases](https://github.com/vllm-project/vllm/releases), [eurokommerz](https://eurokommerz.at/blog/blackwell-rtx-sm120-software-support/)
- llama.cpp ships Windows x64 CUDA 13.5 and CUDA 12.4 builds. Its release notes mention MXFP4 and F8 e4m3 (SYCL) work, but no NVFP4. — [llama.cpp releases](https://github.com/ggml-org/llama.cpp/releases)
- vLLM 0.33.0 added Recursive Flint "BF16 and NVFP4 GGUF checkpoints", which suggests an NVFP4-in-GGUF path exists in at least some form. I did not verify llama.cpp CUDA kernels for it. — [vLLM releases](https://github.com/vllm-project/vllm/releases)
- NInfer targets `sm_120a` explicitly with NVFP4, FP8 E4M3 row-256 KV, or INT8 group-64 KV. — [Neroued/ninfer](https://github.com/Neroued/ninfer)
- TensorRT-LLM on sm120: NVFP4, MXFP4 and FP8 per-tensor yes; FP8 block and NVFP4 KV no. Windows deprecated. — [eurokommerz](https://eurokommerz.at/blog/blackwell-rtx-sm120-software-support/), [TensorRT-LLM release notes](https://nvidia.github.io/TensorRT-LLM/release-notes.html)
- Quality cost of NVFP4 vs GGUF Q4_K_M on Qwen3.8-27B (cited by a community member, unverified): q_avg 92.5 vs 93.2, HumanEval 89.6 vs 94.5. — [HF discussion #132](https://huggingface.co/Qwen/Qwen3.8-27B/discussions/132)

### Inferences
- On this 5090 with driver 610.74 (R6xx, newer than R580), every engine's CUDA 13.x requirement is met.
- NVFP4 is the speed path but carries a measurable code-quality cost compared with Q4_K_M in the one comparison I found. GGUF Q4/Q5 on llama.cpp remains the quality-safe Windows-native choice.
- NVFP4 KV cache is not yet worth it for a single user. It is slower in prefill and marked experimental in SGLang. FP8 KV is the recommended default.

### Gaps
- I found no authoritative statement on whether llama.cpp CUDA has native NVFP4 (FP4 tensor-core) GEMM kernels for sm_120. The release notes visible to me did not mention NVFP4.
- FlashAttention-4 support on sm_120 is unclear.
- ExLlamaV3 Blackwell-specific status: no source found.

## 3. Measured single-user decode and prefill on the 5090

### Takeaway
For Qwen3.8-27B, the de facto comparison model, single-user decode on the 5090 falls into roughly four tiers: llama.cpp Q4 without speculation at about 70–80 tok/s; vLLM NVFP4 + MTP-2/3 at about 100–123 tok/s; SGLang NVFP4 + MTP at about 114 tok/s; and vLLM + DFlash or NInfer NVFP4 + MTP-3 at about 190–300 tok/s. Prefill ranges from about 2.5k tok/s (llama.cpp Q4) to about 10–13k tok/s (NInfer and vLLM DFlash). Most benchmarks are community-run with non-identical conditions.

### Cited Findings
- **NInfer (self-reported, README):** Qwen3.8-27B NVFP4 + MTP3 reaches 231.7 tok/s decode, with prefill of 12,819 tok/s at 7,680 tokens and 4,016 tok/s at 260,096 tokens. Qwen3.6-27B NVFP4 reaches 252.2 decode. Qwen3.6-35B-A3B int reaches 779.6 decode and 17,705 tok/s prefill. — [Neroued/ninfer](https://github.com/Neroued/ninfer)
- **NInfer, measured locally on this 5090 (2026-09-18, WSL2):** 193 tok/s decode (MTP 69% acceptance), 9.9k tok/s prefill at 7.7k context, 72–127 ms TTFT. — [AGENTS.md](file:///C:/Dev/local-llm/AGENTS.md)
- **vLLM (Aug 2026, HF thread):** 0.27.1 NVFP4 + `qwen3_5_mtp` n=3 gives about 123 tok/s at 8K and 90 at 60K, with 6,260 tok/s prefill at 60K. A main-branch build with a DFlash FP8 drafter n=6 gives about 304 tok/s at 8K on code and 221 at 60K, with about 12,500 tok/s prefill at 60K. A reproduction measured 222 tok/s. DFlash acceptance on prose was disputed: the original post said 65%, the reproduction found 1.6–2.6%. — [HF discussion #132](https://huggingface.co/Qwen/Qwen3.8-27B/discussions/132)
- **llama.cpp (same thread):** Qwen3.8-27B UD-Q4_K_XL measured 76.0 tok/s decode in llama-bench without MTP, pp512 2,534 and pp2048 1,901 tok/s. The server with MTP measured 70.5 decode and 189 ms TTFT. Another member cites 78.9 tok/s for Q4_K_M. — [HF discussion #132](https://huggingface.co/Qwen/Qwen3.8-27B/discussions/132)
- **SGLang vs vLLM (16 Aug 2026, Qwen3.8-27B NVFP4):** SGLang with NEXTN/MTP reaches 113.75 tok/s single-user. vLLM 0.27.1 reaches 57.83 without MTP, 85.63 with MTP-1 and 100.33 with MTP-2. SGLang is about 11.8% faster single-user, but the author calls this a trend, not a strict A/B (2,048 vs 512 output tokens). — [wiselychen transcript](https://en.wiselychen.com/en/youtube-qwen38-27b-rtx5090-sglang-vllm-mtp-transcript/)
- **Power:** vLLM drew 380–520 W vs about 120 W for llama.cpp in one user's report, which another member disputed. — [HF discussion #132](https://huggingface.co/Qwen/Qwen3.8-27B/discussions/132)
- **TensorRT-LLM vs vLLM (Oct 2026, one source, OS unstated):** single request 73.0 vs 68.5 tok/s; vLLM 57% faster at 32 concurrent. — [computingforgeeks TRT-LLM vs vLLM](https://computingforgeeks.com/tensorrt-llm-vs-vllm/) (via search summary)
- **vLLM vs llama.cpp generic:** single-stream 85.7 vs 77.8 tok/s; 936 vs 369 at 32 concurrent. — [computingforgeeks Ollama vs vLLM vs llama.cpp](https://computingforgeeks.com/ollama-vs-vllm-vs-llama-cpp/) (model unspecified in the summary)
- **LM Studio on Windows:** about 55 tok/s for Qwen3.8-27B Q4_K_M (secondary aggregator, unverified). — [vdf.ai](https://vdf.ai/blog/rtx-5090-local-llm/) or [local-llm.net](https://www.local-llm.net/benchmarks/rtx-5090/) (search summary did not attribute it precisely)
- **HF dataset witcheer/rtx-5090-benchmarks:** about 303 tok/s tg for a Q4_K_M model on llama.cpp b9653, and about 300 tok/s for NVFP4 on vLLM 0.25.1. The model size is not stated in the snippet, so it is likely a smaller model. — [witcheer dataset](https://huggingface.co/datasets/witcheer/rtx-5090-benchmarks)
- **Local Bonsai (PrismML llama.cpp fork, PQ2_0 ternary 27B):** 121–126 tok/s decode at 128k context; prefill 2,617 tok/s for a 9k prompt. Vendor figures are about 130 decode and about 3,900 prefill. — [AGENTS.md](file:///C:/Dev/local-llm/AGENTS.md)
- **Low-quality sources:** markaicode reports llama.cpp at 42 tok/s and vLLM at 48.2 tok/s on Llama 3 8B Q4_K_M, which is implausibly low for a 5090. Treat it as unreliable. — [markaicode](https://markaicode.com/benchmarks/rtx-5090-inference-benchmark/)

### Inferences
- For a 27B dense model on one 5090, the speed ranking is roughly NInfer ≈ vLLM+DFlash > SGLang+MTP ≈ vLLM+MTP > TRT-LLM ≈ llama.cpp ≈ Ollama ≈ LM Studio. The gap comes almost entirely from NVFP4 combined with speculation. Without speculation, vLLM NVFP4 (58 tok/s) is slower than llama.cpp Q4 (76 tok/s).
- MoE models (Qwen3.6-35B-A3B) run 3–4x faster than 27B dense on every engine. For a "fast agentic driver" this matters more than the choice of engine.

### Gaps
- I found no rigorous same-model, same-quant, same-prompt head-to-head across five or more engines on a 5090. Every comparison above mixes quant formats and settings.
- ExLlamaV3 5090 numbers: none found.
- Ollama-specific 5090 numbers for Qwen3.8-27B: none found beyond the local Swift measurements in AGENTS.md (relative timings only).

## 4. Speculative decoding (MTP, EAGLE, DFlash) per engine and real speedups

### Takeaway
MTP is now nearly universal: llama.cpp `draft-mtp`, LM Studio 0.4.14+, vLLM, SGLang NEXTN, NInfer MTP-3. On vLLM and SGLang with NVFP4 it reliably gives +50–75%. On llama.cpp with GGUF the results vary: some users get 1.4–3x, others get no gain or a slowdown, depending on build, draft count and context length. Block-diffusion drafters (DFlash/DSpark) are the 2026 frontier: vLLM, Ollama and llama.cpp support them for specific models, with up to about 2.5x on code, but acceptance on prose is disputed.

### Cited Findings
- vLLM MTP on Qwen3.8-27B NVFP4: MTP-1 gives +48%, MTP-2 gives +73.5% single-user. Acceptance averages about 69% (79–80% on the first draft token, 58–59% on the second). — [wiselychen](https://en.wiselychen.com/en/youtube-qwen38-27b-rtx5090-sglang-vllm-mtp-transcript/)
- SGLang NEXTN acceptance is 78–88% single-user. — [wiselychen](https://en.wiselychen.com/en/youtube-qwen38-27b-rtx5090-sglang-vllm-mtp-transcript/)
- llama.cpp MTP: about +20% at short context but slower past 100K, per a community tester cited by the author. — [wiselychen](https://en.wiselychen.com/en/youtube-qwen38-27b-rtx5090-sglang-vllm-mtp-transcript/)
- llama.cpp MTP results conflict. One user saw MTP slower (21.7% acceptance), later blamed on an old build and n-max=8. Another gets over 70% acceptance with n=2 and p-min 0.69. A third saw n=8 give about 3x on final code (85.4% acceptance at 64.97 t/s) and about 2x on lower-acceptance content. — [HF discussion #132](https://huggingface.co/Qwen/Qwen3.8-27B/discussions/132)
- One blog claims llama.cpp MTP gives 1.4–2.2x on Qwen3.6 with identical outputs (RTX 6000 Ada). A 19-config benchmark of Qwen3.6-35B-A3B on an RTX 3090 found no net speedup from draft speculation. — [saram.io / neoteric / search summary](https://www.neoteric.no/blog/llama-cpp-mtp-speculative-decoding) (secondary sources)
- llama.cpp has DSpark support for Inkling 2 (b12720), aligned to `n_max` "same as the other DSparks". — [llama.cpp releases](https://github.com/ggml-org/llama.cpp/releases)
- vLLM 0.32–0.34: DFlash2 drafter for GLM-5.3-Flash; XPress refiner for DFlash/DSpark; FLy lossy verification is opt-in; suffix decoding on MRv2; plugin speculators; draft KV matches the target dtype; Medusa and MLP speculators removed. — [vLLM releases](https://github.com/vllm-project/vllm/releases)
- vLLM DFlash n=6 with a 2.12 GB FP8 drafter on Qwen3.8-27B: about 304 tok/s on code at 8K vs about 123 tok/s with MTP-3. Acceptance is 86–95% on tool calls and code. — [HF discussion #132](https://huggingface.co/Qwen/Qwen3.8-27B/discussions/132)
- Ollama: DFlash draft for Nemotron 3.5 Bolt (v0.40.10) and DFlash2 on MLX (v0.40.12). I found no MTP. — [Ollama releases](https://github.com/ollama/ollama/releases)
- LM Studio: MTP stable in 0.4.14; MTP assistant drafters in 0.4.22. — [LM Studio changelog](https://lmstudio.ai/changelog/lmstudio)
- NInfer: MTP for all models, MTP3 in benchmarks, DFlash for some models with companion weights. Locally it measured 69% MTP acceptance. — [Neroued/ninfer](https://github.com/Neroued/ninfer), [AGENTS.md](file:///C:/Dev/local-llm/AGENTS.md)
- A third-party llama.cpp fork (AtomicBot-ai) adds TurboQuant KV plus Gemma 4 MTP and Qwen 3.6 NextN, claiming +30–50%. — [AtomicBot-ai fork](https://github.com/AtomicBot-ai/atomic-llama-cpp-turboquant)
- Incompatibility: TurboQuant 4-bit KV plus speculative decoding produced degenerate output in vLLM, so FP8 KV is recommended. — [HF discussion #132](https://huggingface.co/Qwen/Qwen3.8-27B/discussions/132)
- No Ternary-Bonsai-2 drafter exists. — [AGENTS.md](file:///C:/Dev/local-llm/AGENTS.md)

### Inferences
- On llama.cpp, tune MTP with a small n (2–3) and a p-min around 0.6–0.7, and benchmark at your actual context length. Defaults or large n can lose speed.
- Agentic coding (code and tool-call tokens) is the best case for speculation because acceptance is highest there. Speculation speedups should hold up better in opencode than in prose benchmarks.

### Gaps
- I could not confirm the PR number or date for llama.cpp's MTP merge from the primary source.
- No EAGLE-3 numbers on a 5090 for Qwen3.8-27B were found.
- ExLlamaV3 and TabbyAPI speculative support status: not researched.

## 5. OpenAI-compatible tool calling: parsed `tool_calls`, reasoning separation, Harmony

### Takeaway
vLLM and SGLang with `--tool-call-parser qwen3_coder --reasoning-parser qwen3` are the most battle-tested path for Qwen3.x XML tool calls. llama-server `--jinja` works for Qwen3.8-27B (locally verified clean), but it has an open bug for Qwen3.8-Flash-Next where tool calls leak into content. Ollama recently fixed tool-schema stripping. gpt-oss Harmony parsing has had bugs in vLLM (fixed) and LM Studio. NInfer claims tool support, but locally its `<tool_call>` XML landed as text in opencode.

### Cited Findings
- llama.cpp issue #30078: on Qwen3.8-Flash-Next with `--jinja`, tool-call blocks are returned stochastically as plain content (`finish_reason: stop`). Both the XML function-tag form and the JSON-args form leak, causing "silent tool-call drops" plus an nlohmann 302 error mid-stream. The reporter has a patch but merge status is unknown. — [llama.cpp issue #30078](https://github.com/ggml-org/llama.cpp/issues/30078)
- Without `--jinja`, llama-server falls back to a heuristic parser that passes delimiters through as text. Old builds are a common cause on Qwen3 and DeepSeek-R1. — [Netclaw troubleshooting](https://netclaw.dev/troubleshooting/llama-cpp/)
- Community fixed chat templates for Qwen are maintained for llama.cpp. They recommend `--jinja` plus a reasoning format so thinking tokens do not leak and interrupt tool calls. — [froggeric/Qwen-Fixed-Chat-Templates](https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates)
- Local verification (2026-09-18) with the PrismML llama-server and `--jinja`: `reasoning_content` stays cleanly separate, and a forced tool call produced a single clean `tool_calls` with `finish_reason=tool_calls` at temp 0.65. At temp 1.0 it triple-fired. — [AGENTS.md](file:///C:/Dev/local-llm/AGENTS.md)
- Local NInfer: under opencode, the model's `<tool_call>` XML arrived as a `text` part rather than a parsed tool call, and the session died with `finish=length`. `tool_choice: required` returned HTTP 400. — [AGENTS.md](file:///C:/Dev/local-llm/AGENTS.md)
- vLLM and SGLang Qwen3.8-27B deployments use `--tool-call-parser qwen3_coder --reasoning-parser qwen3` (plus `--enable-auto-tool-choice` on vLLM). The HF thread reports correct tool calling with no parser failures. — [wiselychen](https://en.wiselychen.com/en/youtube-qwen38-27b-rtx5090-sglang-vllm-mtp-transcript/), [HF discussion #132](https://huggingface.co/Qwen/Qwen3.8-27B/discussions/132)
- vLLM 0.32.0 added a generic `--tool-call-parser hf` that reads the checkpoint's `response_template`. — [vLLM releases](https://github.com/vllm-project/vllm/releases)
- Thinking exhaustion: at 70K+ context, Qwen3.8 thinking can consume the window (`finish=length`, empty content). The fix is `thinking_token_budget`, e.g. 300, in vLLM. The same failure mode was seen locally with NInfer, fixed by `--default-thinking-budget 2048`, and with Bonsai at reasoning budget 8192. — [HF discussion #132](https://huggingface.co/Qwen/Qwen3.8-27B/discussions/132), [AGENTS.md](file:///C:/Dev/local-llm/AGENTS.md)
- Ollama v0.40.17 (10 Nov 2026): API tool definitions now keep JSON-Schema keywords; older builds "silently stripped" them. v0.40.12 fixed tool-only assistant turns (Kimi CLI). v0.40.14 stopped forcing temperature 1.0 on OpenAI endpoints. — [Ollama releases](https://github.com/ollama/ollama/releases)
- gpt-oss / Harmony: vLLM's gpt-oss tool parser is a stub, with parsing done by HarmonyParser. PR #29236 fixed dropped tool calls with custom tools or MCP by extracting them from the commentary channel. Issues #22519 and #22515 covered gpt-oss-20b tool-call token errors, and #22515 was fixed by updating `generation_config.json`. — [vLLM gptoss parser docs](https://docs.vllm.ai/en/stable/api/vllm/tool_parsers/gptoss_tool_parser/), [vLLM PR #29236](https://github.com/vllm-project/vllm/pull/29236), [smithery troubleshooting](https://smithery.ai/skills/bbrowning/troubleshooting-gpt-oss-and-vllm-errors)
- LM Studio Harmony bug: the tool call succeeds, then generation crashes on a function-recipient marker. — [lmstudio-js #493](https://github.com/lmstudio-ai/lmstudio-js/issues/493)
- gpt-oss-120b emitted a tool call followed by hallucinated content. One workaround was removing the `<|call|>` EOS (id 200012). — [HF gpt-oss-120b discussion #151](https://huggingface.co/openai/gpt-oss-120b/discussions/151)
- TabbyAPI: the GLM4.5 tool parser converts numeric-looking string arguments to integers (known bug, per one blog). — [mindstudio GLM-5.3 EXL3](https://www.mindstudio.ai/blog/glm-5-3-uncensored-exl3-local)

### Inferences
- For opencode and agentic use, the reliability ranking is roughly vLLM/SGLang with explicit parsers ≥ llama-server `--jinja` with a recent build and good template > Ollama (improving, but with a context-truncation history) > NInfer, TabbyAPI and LM Studio for Harmony, each of which has model-specific parser caveats.
- The NInfer blocker in AGENTS.md matches the llama.cpp #30078 failure class: well-formed Qwen XML tool calls not lifted into `tool_calls`. A tolerant post-parse fallback, or putting a proxy such as LiteLLM in front, is the generic fix.
- Lower temperature (about 0.6–0.7) reduces duplicate tool-call firing on llama-server. That is a local observation, not externally verified.

### Gaps
- I did not determine whether llama.cpp #30078's patch has merged.
- No current (Nov 2026) llama.cpp or Ollama gpt-oss Harmony tool-call status was found.
- GLM-5.x tool-call parser quality across engines was not researched beyond the TabbyAPI note.
- NInfer's `tool_calls` emission format: the README does not document it, so it is unknown whether newer commits fixed the opencode issue.

## 6. Long context (128k–256k): KV quantization, prefix caching, memory

### Takeaway
128k–200k on a 27B model fits on one 5090 with FP8 KV (vLLM, NInfer) or q4_0/q8_0 KV (llama.cpp). Qwen3.5/3.8 hybrid attention, with Mamba-like linear layers plus a few full-attention layers, keeps KV small. Even 262k (NInfer eval) and 451k (patched vLLM NVFP4 KV) have been demonstrated. Decode drops roughly 25–30% from 8K to 60K, and speculative gains shrink at long context on llama.cpp.

### Cited Findings
- vLLM with Qwen3.8-27B NVFP4, FP8 KV and DFlash ran at 195K context (`--gpu-memory-utilization 0.92`). Decode fell from about 304 tok/s at 8K to 221 at 60K. An earlier MTP setup at 98K context had an FP8 KV pool of about 225K tokens. 64K with 128 sequences was worse because "the Mamba state cache starved the KV pool". — [HF discussion #132](https://huggingface.co/Qwen/Qwen3.8-27B/discussions/132)
- llama-server ran 180K context with `--no-context-shift`, and another user ran 225,536 context with q4_0 K/V cache and `--kv-unified`, both on Qwen3.8-27B GGUF. — [HF discussion #132](https://huggingface.co/Qwen/Qwen3.8-27B/discussions/132)
- A patched vLLM ran Qwen3.8-27B NVFP4 with vision and a 451K-token NVFP4 KV cache on one 5090. — [co-l gist](https://gist.github.com/co-l/c2aeaf40b53fcacfe9dd3293be75f23a)
- NVFP4 KV uses about 56% of FP8 KV memory (4.5 vs 8 bits). SGLang's NVFP4 KV shows small accuracy drops vs FP8 on Qwen3.8-27B (LMSYS) but is experimental. — [eurokommerz](https://eurokommerz.at/blog/blackwell-rtx-sm120-software-support/)
- NVFP4 KV prefill is about 1.7–1.8x slower than FP8 on SM120. — [vLLM issue #50416](https://github.com/vllm-project/vllm/issues/50416)
- NInfer: a shared KV pool sized at startup, prefix retention, optional pinned host memory on 5090, `max_context` up to 240k in the example config, evals at 262,144. Prefill holds 4,016 tok/s at 260K for Qwen3.8-27B. — [Neroued/ninfer](https://github.com/Neroued/ninfer)
- Locally, NInfer prefix cache hit 99%+ on repeated cycles. WSL needed 56 GB RAM because the engine sizes its KV pool at startup. — [AGENTS.md](file:///C:/Dev/local-llm/AGENTS.md)
- vLLM prefix caching: v0.33.0 lookahead block hashes keep EAGLE/MTP prefix-cache hits (on by default). v0.34.0 adds opt-in cache-aware admission and changes the default block size from 16 to 64. — [vLLM releases](https://github.com/vllm-project/vllm/releases)
- SGLang deployments in the Aug 2026 benchmark used `--disable-radix-cache` and `--mamba-full-memory-ratio`. At 8 users the KV pool shrank to about 7.7K tokens. — [wiselychen](https://en.wiselychen.com/en/youtube-qwen38-27b-rtx5090-sglang-vllm-mtp-transcript/)
- Ollama v0.40.15 added YaRN long-context scaling for Qwen3/Qwen3.5. v0.40.16 made `/v1/responses` stop silently truncating. v0.40.17 changed the context-shift setting so it no longer reloads the model. — [Ollama releases](https://github.com/ollama/ollama/releases)
- Local Ollama past 32k: server-side truncation caused 500-loops (Sep 2026). — [AGENTS.md](file:///C:/Dev/local-llm/AGENTS.md)
- Bonsai ternary 27B: 64 KiB/token KV, 128k = 8 GB, about 21 GB total with weights. — [AGENTS.md](file:///C:/Dev/local-llm/AGENTS.md)
- llama.cpp MTP slows past 100K context, per a community report. — [wiselychen](https://en.wiselychen.com/en/youtube-qwen38-27b-rtx5090-sglang-vllm-mtp-transcript/)

### Inferences
- For 128k+ agentic use, prefer vLLM (FP8 KV, prefix caching, MTP or DFlash) or NInfer if tool calls work; otherwise llama-server with q8_0/q4_0 KV and `--no-context-shift`. Ollama's history of silent truncation makes it the riskiest choice at long context. The Nov 2026 fixes may help but are not verified.
- Thinking-budget caps are mandatory at long context on every engine, or `finish=length` produces empty turns.

### Gaps
- No needle-in-haystack or usable-context quality comparison across engines on a 5090 was found.
- ExLlamaV3's Q4/Q6 KV cache at 128k+ on a 5090: not researched.
- I did not verify whether Ollama's current default `num_ctx` and server-side truncation behavior changed in Nov 2026.
