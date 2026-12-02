# 分支整合与代码状态

## 1. 分支情况

| 原分支 | 基线提交 | 原始定位 | 处理方式 |
|---|---|---|---|
| VALOR-v1 | 9fc6647（整合前）；cfa5449（整合后） | Python 权利、质量、审计、经济和实验系统 | 当前统一工作分支，已合入 DDTM EVM/Go 原型 |
| work/unified-data-trading-20261202 | eb1a87c01e85f0bef651a06833b3fcdd49367b3a | 文件级整合分支 | PR #2 已合并，分支保留用于追溯 |
| feature/system-integration-v1 | 3ba83a611753155c0bd464469b55fecd5054fcdf | Solidity、Groth16、网关和本地 EVM 交易原型 | 经过选择后复制必要代码，原分支保持不变 |
| master | bfa0926d9ee09c74b4d45eb0e34dcdc9c8bad763 | 较早的 DDTM 项目历史 | 保留，不作为当前工作分支 |
| main | de2f61a7ab25da935dbf33b92e29b813fd042ae3 | 较早的项目分支 | 保留，不作为当前工作分支 |

VALOR-v1 与 feature/system-integration-v1 没有共同 Git 历史，GitHub compare 返回 No common ancestor。原 PR #1 已关闭且未合并。因此没有直接合并两条无共同历史的原始分支。本次在 VALOR-v1 基础上建立统一整合分支，复制经过选择的目录和文件，再通过 PR #2 将整合结果合并回 VALOR-v1。

统一工作分支：VALOR-v1。整合来源分支 work/unified-data-trading-20261202 已通过 PR #2 合并，合并提交为 cfa5449f3b52e2d4c1c423522f937cd33116cd63。整合来源分支继续保留用于追溯。

原始分支和原始提交均保留，后续可以逐项追溯来源。

## 2. 统一工作分支包含的内容

### VALOR Python 系统

保留原分支的 Python 代码、配置、测试、实验结果和机制文档，包括：

- 数据资产和权利束；
- ODRL 语义映射；
- 数据质量和隐私保护审计；
- 分布式审计节点、委员会分配和 BFT 概率模型；
- Reverse VCG、Data-VOI、责任和定价；
- 用途控制、数据血缘、交易编排和实验框架。

### DDTM EVM/Go 原型

从 feature/system-integration-v1 选择复制：

- ddtm_evm：Solidity 交易合约、Hardhat 配置、部署脚本和真实证明测试；
- ddtm_zkp：Go 依赖、V1 电路、V1 setup/prove/prover 命令；
- services/gateway：交易 API、加密交付、数据库、Silo（S3 兼容对象存储） 和事件索引；
- docker-compose.yml、Makefile、.env.example；
- scripts/onchain：本地交易和争议流程脚本；
- docs/onchain：原型系统设计、数据模型、证明输入、状态机、接口和限制说明；
- .github/workflows/v1-ci.yml：统一工作分支的验证流程。

### 明确没有导入的内容

- MockVerifiers.sol；
- 使用 MockVerifiers 的 ddtm_test.js；
- 旧版 ddtm_v22 和 ddtm_zkp 编译二进制；
- 旧版 iteration1_2.go 和旧版 pi_q.go；
- 旧版 PBFT 模拟器结果；
- 原分支的旧 README 和过时构建记录。

这些文件仍保留在 feature/system-integration-v1 原分支，不影响历史追溯。统一工作分支的合约测试只保留真实 Groth16 集成测试。

## 3. 现有实现与统一架构的对应关系

| 统一架构能力 | 当前代码 | 状态 |
|---|---|---|
| 数据资产和版本 | valor/asset/ | 已有基础实现 |
| 基础权利表达 | valor/rights/ | 已有基础实现，需扩展交易类型和多方权益 |
| 用途控制 | valor/usage/ | 已有基础实现，需扩展持续授权和更多交付方式 |
| 质量评估 | valor/quality/ | 已有实现，当前质量指标和数据类型有限 |
| 分布式审计 | valor/distributed/、valor/privacy_audit/ | 已有 Python 审计和节点流程 |
| 审计委员会经济分配 | valor/market/committee_allocation.py、reverse_vcg.py | 已有基础机制 |
| BFT 安全和活性分析 | valor/security/bft.py | 已有概率模型，不是实际联盟链共识部署 |
| 数据价值和价格边界 | valor/valuation/、valor/pricing/ | 已有机制实现 |
| EVM 交易状态机 | ddtm_evm/contracts/DDTM.sol | 已有本地 EVM 原型 |
| Groth16 质量证明 | ddtm_zkp/v1/circuits/ | 已有固定格式电路 |
| Groth16 交付证明 | ddtm_zkp/v1/circuits/ | 已有固定格式电路 |
| Groth16 密钥证明 | ddtm_zkp/v1/circuits/ | 已有固定格式电路 |
| 加密数据交付 | services/gateway/ | 已有 AES-GCM、RSA-OAEP 和 Silo（S3 兼容对象存储） 路径 |
| VALOR 与 EVM 端到端连接 | 尚无统一适配器 | 未实现 |
| 多交易类型智能合约 | 尚无统一协议对象 | 未实现 |
| 分布式审计委员会链上确认 | 尚未接入 EVM 合约 | 未实现 |
| 多机构共识网络 | 当前只有本地 Hardhat 节点 | 未实现 |
| 完整数据权利和衍生权益 | 尚无完整 DataTransactionAgreement | 未实现 |

## 4. DDTM V1 当前限制

1. 本地参考环境使用单个 Hardhat 节点，不代表多机构联盟链。
2. 合约争议处理使用单一 arbitrator 地址，不能代表分布式审计委员会。
3. 当前质量电路固定使用 16 个字段元素表达 4 条记录，不能直接处理任意大小和任意结构的数据集。
4. 质量电路检查记录数量、字段范围和时间条件，不代表通用语义质量评估。
5. AES-256-GCM 和 RSA-OAEP 在电路外执行，电路验证的是明确设计的承诺、绑定和摘要关系。
6. Groth16 本地可信设置仅用于研究复现，正式部署需要受治理的多方可信设置仪式和密钥版本管理。
7. 当前交易模型以数据挂牌、买方托管、质量证明、交付证明、密钥释放和结算为主，尚未支持全部交易类型和持续授权条件。

## 5. VALOR 当前限制

1. VALOR 的交易编排器是 Python 研究和实验入口，尚未通过 EVM 合约执行真实链上交易。
2. RightsBundle 是基础权利束，尚未完整表达多方角色、交易类型、地域、速率限制、过程数据和结果数据权益。
3. Commit-and-Challenge 审计会披露摘要和抽样行，不属于完全零知识证明。
4. BFT 模块提供安全性和活性概率计算，不能替代真实多机构共识网络。
5. 最近记录的论文数学闭合 Gate 为 38/56，通过项不足以宣称数学代码闭环完成。

## 6. 当前统一原则

- VALOR 负责链下经济计算、质量分析、审计任务组织和实验记录。
- DDTM EVM 负责链上交易状态、授权摘要、资金托管和结算执行。
- Go/Groth16 负责明确数学关系的证明生成。
- 网关负责链下加密交付、对象存储和链上接口调用。
- 分布式审计网络负责独立验证和形成多节点审计证书。
- 后续通过明确的交易协议对象和适配接口连接这些模块。

在分布式审计委员会链上接口完成之前，不能将当前单一仲裁地址解释为分布式监管。

## 7. 验证状态

### 统一基线验收结果（2026-12-02）

GitHub Actions：
- 验收提交：62a563d6d087d771ed7962f920eee2c39f190ff9
- 运行记录：https://github.com/1376524890/DDTM_demo/actions/runs/46892494484
- VALOR Python：361 passed，16 warnings，241.80 秒；MNIST 四个官方压缩文件下载并通过 SHA-256 与文件长度校验。
- Go/gnark：V1 电路测试通过，Groth16 setup 和 Solidity 验证器生成通过。
- Hardhat：真实 Groth16 证明集成测试通过。
- Gateway：配置与真实密码学测试通过。
- Docker Compose：配置检查通过。
- 端到端正常交易：完成加密数据交付、解密验证和 CONFIRMED 结算。
- 端到端争议交易：提交证据后进入 DISPUTED，并执行退款至 REFUNDED。

16 条警告来自 scikit-learn LogisticRegression 的收敛提示；测试结果全部通过。该验收只证明当前本地研究原型的测试路径可运行，不代表多机构联盟链、分布式审计委员会、通用数据质量证明或 VALOR-EVM 完整业务适配已经实现。

E0 基线验收已经通过。下一步按 docs/EXPERIMENT_PLAN.md 进入 E1，建立并测试 DataTransactionAgreement，不得把 E0 通过扩大解释为分布式监管和完整数据交易机制已经实现。


### Gateway 测试选择
统一分支只保留配置校验和真实加密功能测试。原分支中依赖替代请求/响应对象、模拟链和数据库、返回合成证明响应的测试没有导入。API 鉴权、事件索引和证明服务的完整验证由本地真实服务端到端脚本覆盖，后续需要补充不依赖替代对象的集成测试。
