import torch


print(torch.cuda.device_count())  # 显示可用GPU数量
for i in range(torch.cuda.device_count()):
    print(f"GPU {i}: {torch.cuda.get_device_name(i)}")
