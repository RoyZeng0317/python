import torch

# input = ""

# model = ("sigmoid")

try:
    output = model(input)
except torch.cuda.OutOfMemoryError:
    print('GPT 記憶體不足，請降低 Batch Size 或選擇 CPU 進行訓練')
    raise
