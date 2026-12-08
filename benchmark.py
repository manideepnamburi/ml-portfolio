import time
import torch

print(f"PyTorch {torch.__version__} | CPU threads: {torch.get_num_threads()}")

n = 2000
a = torch.randn(n, n)
b = torch.randn(n, n)

torch.mm(a, b)  # warm-up run

runs = 10
start = time.perf_counter()
for _ in range(runs):
    torch.mm(a, b)
avg = (time.perf_counter() - start) / runs

gflops = (2 * n**3) / avg / 1e9
print(f"Avg per matmul: {avg*1000:.1f} ms  |  ~{gflops:.0f} GFLOPS")