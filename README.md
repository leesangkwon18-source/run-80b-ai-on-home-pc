# Running an 80B AI model on an ordinary home PC

**📖 Full guide on my homepage (Korean): [k9withpol.com](https://k9withpol.com/board/post/20261229033330-44cb4a)**
Step-by-step instructions, all test results, failures and Q&A are there. Your browser's translate function can turn it into English. This page is only a short summary.

---

**Result: 39.7 tokens per second with an 80B model, on a PC with 32 GB of RAM and an 8 GB graphics card.** A 35B model on the same PC runs at 38.4. The bigger model was as fast, but its answers were not clearly better.

I am not a developer. I did this at home to learn, with help from an AI assistant (Claude). The program that makes it possible is [BigMoeOnEdge](https://github.com/Helldez/BigMoeOnEdge) by Helldez. I did not write it.

> **In plain words:** You own 80 books, but only a few fit on the desk. Keep the ones you use most on the desk and fetch the rest from the shelf when you need them.

## My PC

Windows 11, Intel i5-10400F, 32 GB RAM, NVIDIA RTX 4060 (8 GB), NVMe SSD. BigMoeOnEdge 0.59.0.

## What I measured

| Model | Total / active at once | File | Program | Tokens per second |
|---|---|---|---|---|
| **Qwen3-Next 80B** | 80B / 3B | 26.2 GB | BigMoeOnEdge | **39.7** |
| Qwen3.6 35B (baseline) | 35B / 3B | 22.1 GB | llama.cpp | 38.4 |
| Kimi Linear 48B | 48B / 3B | 22.7 GB | BigMoeOnEdge | 27.6 |
| NemoChonk Nano 95B | 95B / 6.7B | 28.1 GB | BigMoeOnEdge | 17.7 |
| Solar Open 100B | 100B / 12B | 23.4 GB | BigMoeOnEdge | 14.7 |

These are speeds after warming up, except Kimi, which was measured in one round only. The first few answers are much slower, about 14 to 20 tokens per second for the 80B.

## What I learned

1. **"Active at once" matters more than total size.** The 80B uses 3B at a time and is fast. The 95B uses 6.7B and is less than half as fast.
2. **It only works with Mixture-of-Experts (MoE) models,** and every layer must have the same number of experts. One 74B model did not, and it ran at 3.7.
3. **Bigger did not mean better answers.** On my 12 questions the 80B got 8 right, the 35B got 7, and the slow 95B got 10. That is a small test, graded by the AI assistant.
4. **If the whole model fits in your memory, use llama.cpp.** It was faster.
5. **Read the answers, not only the speed.** The 80B invented a law article even when told not to. The Solar file was compressed so heavily that it repeated itself, so do not judge the original Solar model by it.

## The command I used

```powershell
.\bmoe-server.exe --chat-only -m C:\bigmoe\model\Qwen3-Next-80B-A3B-Instruct-UD-IQ2_XXS.gguf -c 8192 --no-auto --threads 4 --moe-stream --cache-mb 19000 --device-cache-mb 4600 --ubatch 512 --gpu-layers 49 --dense-mapped token_embd.weight --tensor-overrides 'blk\.[0-9]+\.ffn_(up|down|gate_up|gate)_(ch|)exps'
```

Then open `http://127.0.0.1:8765/` in a browser. It opens only on your own PC. Close other large programs first, because this fills almost all of the memory. If the first answer never comes, lower `--device-cache-mb`.

Model file: [unsloth/Qwen3-Next-80B-A3B-Instruct-GGUF](https://huggingface.co/unsloth/Qwen3-Next-80B-A3B-Instruct-GGUF)

## Check a model before you download 30 GB

[check_moe.py](check_moe.py) reads only the first 60 MB of a model file and prints `OK` if every layer has the same number of experts. It needs Python and nothing else. `OK` does not promise that the model will be fast.

```powershell
python check_moe.py https://huggingface.co/unsloth/Qwen3-Next-80B-A3B-Instruct-GGUF/resolve/main/Qwen3-Next-80B-A3B-Instruct-UD-IQ2_XXS.gguf
```

## More

- **[Full guide with all the details (Korean)](https://k9withpol.com/board/post/20261229033330-44cb4a)**
- [My homepage](https://k9withpol.com)

Measured December 27 to 29, 2026. I am still testing more models.
