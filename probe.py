# 2. Свёрточная нейросеть на PyTorch: Conv2d, BatchNorm, MaxPool, Dropout

import torch
import torch.nn as nn


class SimpleCNN(nn.Module):
    def __init__(self, in_channels=1, num_classes=10, p_dropout=0.25):
        super().__init__()
        self.nnlayer = nn.Sequential(
            nn.Conv2d(in_channels, 16, kernel_size=3, padding=1),
            nn.BatchNorm2d(16),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(16, 32, kernel_size=3, padding=1),
            nn.BatchNorm2d(32),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Flatten(),
            nn.Dropout(p_dropout),
            nn.Linear(1568, num_classes),
        )

    def forward(self, x):
        return self.nnlayer(x)


torch.manual_seed(0)
model = SimpleCNN()
x = torch.randn(8, 1, 28, 28)
assert tuple(model(x).shape) == (8, 10), "Выход для батча (8, 1, 28, 28) — логиты формы (8, 10)"
print(SimpleCNN())
print(SimpleCNN()(torch.randn(8, 1, 28, 28)).shape)
print(SimpleCNN(in_channels=3, num_classes=5)(torch.randn(2, 3, 28, 28)).shape)
print(sum(p.numel() for p in SimpleCNN().parameters()))
