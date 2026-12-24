Giles Thomas 训练小型 GPT-2 模型时，手写的 RMSNorm 比 LayerNorm 快约 2.5%。换用 PyTorch 内置实现，两者都快了约一成，彼此却只差约 0.5%。
