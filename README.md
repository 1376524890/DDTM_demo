# DDTM：去中心化数据交易与分布式审计框架

本仓库用于研究和实现一种总体去中心化的数据要素交易框架：买卖双方自主协商并执行交易，多个独立机构共同维护交易账本，分布式审计节点验证交易过程，智能合约依据可验证结果执行授权、托管和结算。

## 当前统一工作基线

- 当前统一工作分支：VALOR-v1（PR #2 已合并）
- 整合来源分支：work/unified-data-trading-20261202（保留用于追溯）
- 统一合并提交：cfa5449f3b52e2d4c1c423522f937cd33116cd63
- 原 DDTM 链上原型：feature/system-integration-v1，原始分支保持不变
- 统一设计入口：docs/UNIFIED_ARCHITECTURE.md
- 数据交易模型：docs/DATA_TRANSACTION_MODEL.md
- 经济成本模型：docs/ECONOMIC_MODEL.md
- 代码整合状态：docs/INTEGRATION_STATUS.md
- 后续实验计划：docs/EXPERIMENT_PLAN.md

本分支通过文件级选择整合两个独立代码体系。原分支没有共同 Git 历史，因此没有执行强行合并。原分支和历史提交均予以保留。



> 注意：GitHub 仓库默认分支目前仍为 master。新克隆仓库后需要显式切换到 VALOR-v1；如需让新克隆默认进入统一版本，仓库管理员还需在 GitHub Settings → General → Default branch 中将默认分支改为 VALOR-v1。

## 系统由两套互补的实现组成

### 1. VALOR：Python 机制与实验系统

目录：valor/

当前已有：

- 数据资产、版本、承诺和来源记录。
- 基础权利束、ODRL 语义映射和权利登记。
- 数据质量检测、分布式质量审计和隐私保护抽样审计。
- 审计委员会分配、Reverse VCG、BFT 安全性与活性概率计算。
- 数据价值评估、买卖双方价格边界、保证金和结算。
- 用途控制、访问记录、数据血缘和交易实验编排。

已知状态：VALOR-v1 的历史论文数学闭合 Gate 为 38/56，尚未闭合。统一工作分支已完成本次 Python 全量测试和链上端到端验收，具体结果见 docs/INTEGRATION_STATUS.md。

### 2. DDTM V1：EVM 交易与 Groth16 证明原型

目录：

- ddtm_evm/：Solidity 智能合约和 Hardhat 测试。
- ddtm_zkp/：Go、gnark、Groth16 和 BN254 证明电路。
- services/gateway/：交易接口、加密交付、数据库、对象存储和链上事件索引。
- docker-compose.yml：本地研究环境。
- docs/onchain/：原 EVM 原型的接口、状态机、安全范围和限制说明。

本分支仅导入 V1 电路和真实证明测试所需文件。原分支中的 MockVerifiers.sol、使用模拟验证器的 ddtm_test.js、旧版二进制文件和旧版试验电路没有进入统一工作分支。

当前 EVM 原型仍运行在单个本地 Hardhat 节点，争议处理仍使用单一仲裁地址。它尚未实现真实多机构联盟链共识和分布式审计委员会。

## 已确定的总体设计

1. 买卖双方直接协商交易条件，签署交易协议，并通过智能合约执行交易。
2. 所有交易参与者都能验证交易记录并保存自己的签名凭证；完整账本节点和共识节点由具备运行能力的独立机构共同承担，不强制每个普通买卖方运行完整节点。
3. 平台以分布式审计节点网络的形式组织监管服务，不拥有单方面决定全部交易结果的权限。
4. 支持数据转让、数据许可、委托处理、融合开发、中介服务、数据产品和计算结果等交易形式。
5. 交易协议明确数据范围、权利配置、用途、期限、次数、地域、交付方式、再授权、衍生数据和终止处置。
6. 数据价格、数据处理交付费用、区块链维护费用和审计费用分别核算。
7. 原始数据和证明见证材料原则上保留在链下；链上记录交易状态、承诺、证明摘要、审计签名和结算凭证。

## 同步统一工作分支

~~~bash
git fetch origin
git switch VALOR-v1
git pull --ff-only origin VALOR-v1
~~~

如果本地尚未建立 VALOR-v1 分支：

~~~bash
git fetch origin
git switch --track origin/VALOR-v1
~~~

## 开发与实验入口

### Python 机制与实验

~~~bash
python -m pip install -e ".[dev,quality,torch]"
python scripts/download_mnist.py
python -m pytest -q
python -m valor transaction run --config configs/experiments/full_transaction.json
python -m valor experiment run --config configs/experiments/sweep.json
~~~

### Go 证明电路

~~~bash
cd ddtm_zkp
go test ./v1/... ./cmd/v1setup ./cmd/v1prove ./cmd/v1prover
cd ..
~~~

### EVM 合约、真实证明和网关

需要 Go 1.25、Node.js 22、Docker Compose。

~~~bash
make test-v1
~~~

### 本地端到端环境

~~~bash
cp .env.example .env
docker compose up --build -d
bash scripts/onchain/v1_smoke.sh
bash scripts/onchain/v1_dispute_smoke.sh
~~~

结束后执行：

~~~bash
docker compose down -v --remove-orphans
~~~

注意：down -v 会删除本地 Docker 数据卷。只在确认不再需要本地数据库和对象存储数据时执行。

## 当前不能宣称已经完成的内容

- VALOR 与 EVM 合约尚未形成端到端接口闭环。
- EVM 原型没有真实多机构共识网络。
- EVM 原型仍由单一仲裁地址处理争议。
- 当前质量证明只覆盖固定格式的小型记录、字段范围、完整记录数和时间条件，不代表通用语义质量证明。
- 当前数据交易合约尚未完整支持多种交易类型、复杂权利组合、持续授权和衍生数据权益。
- Commit-and-Challenge 抽样审计不等于完全零知识证明；Groth16 电路只证明其明确约束的关系。
- 当前本地研究原型未经过独立安全审计，不得用于真实资产托管或真实敏感数据交易。

开始新工作前，先阅读 docs/INTEGRATION_STATUS.md 和 docs/EXPERIMENT_PLAN.md。
