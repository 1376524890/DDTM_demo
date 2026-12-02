# 仓库目录与归档规范

## 1. 统一目录结构

~~~text
README.md
AGENTS.md
Makefile
pyproject.toml
.env.example
docker-compose.yml

valor/                 # Python 机制、权利、质量、审计、经济和实验
ddtm_evm/              # Solidity 合约和 Hardhat 真实证明测试
ddtm_zkp/              # Go/gnark V1 电路、setup 和 prove 工具
services/gateway/      # 交易 API、加密交付、数据库和事件索引
configs/               # Python 交易和实验配置
tests/                 # Python 测试
scripts/               # Python 实验脚本
scripts/onchain/       # EVM 端到端实验脚本
docs/                  # 当前统一设计和实验规范
docs/onchain/          # EVM 原型接口、证明和限制文档
docs/archive/          # 已被替代的历史入口文档
reports/               # 可追溯的研究报告和实验结果
data/                  # 数据集；原始数据和大文件不入库
runs/                  # 可再生成的实验运行结果
.work/                 # 本地中间文件，不入库
~~~

## 2. 归档规则

| 内容 | 是否入库 | 说明 |
|---|---|---|
| Python、Solidity、Go 和 Gateway 源代码 | 是 | 需要代码审查和测试 |
| 测试代码 | 是 | 必须使用真实实现，不得使用假验证器 |
| 实验配置和 JSON Schema | 是 | 参数来源和版本必须明确 |
| 统一设计、接口和实验规范 | 是 | 与代码同步维护 |
| 历史规范和旧入口说明 | 是 | 放入历史归档或明确标记为历史 |
| .env、私钥和本地密钥 | 否 | 不得提交 |
| node_modules、Go 二进制和生成密钥 | 否 | 通过构建步骤生成 |
| Hardhat cache、artifacts 和部署本地文件 | 否 | 可再生成 |
| 原始数据、私有见证和本地数据库 | 否 | 保留在受控环境 |
| .work、runs、raw 和可再生成输出 | 否 | 不覆盖已归档报告 |

## 3. 数据和实验归档

每次实验必须记录 experiment_id、git_commit、配置哈希、数据集哈希、随机种子、运行环境和原始日志。不得覆盖已完成实验的原始结果。

## 4. 目录变更

新增或移动顶层目录时，必须同步更新本文件、README 和相关实验入口。任何生成文件都必须明确生成命令和是否应该提交。
