AWS 官方文档讲 Managed Agents on Bedrock 的安全模型：三个身份各给最小权限，tool runner 跑的命令无沙箱、能拿角色凭证，限制要放在 IAM 和网络里。
