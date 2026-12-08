# Hardware Benchmarks
Laptop: Lenovo Yoga 7, i7-1165G7 (4C/8T), 16 GB RAM, Intel Iris Xe (no CUDA)
PyTorch 2.15.0 (CPU), 4 threads

| Test | Result |
|---|---|
| 2000x2000 matmul | 75.6 – 113.7 ms (~141–212 GFLOPS), varies run to run |
| 4000x4000 matmul | 1262 ms (~101 GFLOPS), likely sustained-load throttling |
| qwen2.5:3b (Q4) via Ollama | prompt 32.6 tok/s, generation 6.7 tok/s |

Note: single runs varied ±50%. Laptop results depend on power mode, background load and heat.