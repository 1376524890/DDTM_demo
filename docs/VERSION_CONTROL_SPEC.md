# 统一仓库版本控制规范

## 1. 当前工作分支

- 统一工作分支：work/unified-data-trading-20261202
- 基础分支：VALOR-v1
- 统一工作分支创建时的基础提交：9fc664739da9c56904fa1154e87fc869e45434de
- 原始分支 VALOR-v1、feature/system-integration-v1、main 和 master 保留，不直接删除。

VALOR-v1 与 feature/system-integration-v1 没有共同 Git 历史。统一时采用文件级选择和复制，禁止强行合并不相关历史。

## 2. 设计依据

当前统一设计依据：
- docs/UNIFIED_ARCHITECTURE.md
- docs/DATA_TRANSACTION_MODEL.md
- docs/ECONOMIC_MODEL.md
- docs/INTEGRATION_STATUS.md
- docs/EXPERIMENT_PLAN.md

旧 VALOR 冻结规范保留为历史参考。修改总体设计时必须同步记录设计决策。

## 3. 工作分支策略

- 统一工作分支承载当前整合和实验准备工作。
- 后续较大的功能工作从统一工作分支建立短期功能分支。
- 完成代码审查和测试后，通过 Pull Request 合并回统一工作分支。
- 未通过对应测试的变更不得标记为完成。
- 不得覆盖历史实验报告或修改已经冻结的实验输入。

## 4. 提交规范

采用 Conventional Commits，标题使用中文说明：

~~~text
feat(scope): 新增功能
fix(scope): 修复问题
test(scope): 增加测试
docs(scope): 更新设计或研究文档
refactor(scope): 调整实现结构
build(scope): 更新构建和依赖
chore(scope): 整理仓库和归档
~~~

## 5. 实验提交要求

实验提交必须包含：
- 实验配置和参数来源；
- 数据集版本和哈希；
- 随机种子；
- 运行命令；
- 测试和运行日志；
- 结果文件和指标定义；
- 已知限制。

只完成代码编写但没有运行验证时，必须明确标注“未验证”。

## 6. 安全要求

- 不提交真实私钥、服务凭证和本地环境文件。
- 不得使用 MockVerifiers 或其他假验证器作为正式测试路径。
- 本地研究环境的默认密码只能用于本地测试。
- 不得把单节点 Hardhat 结果表述为真实联盟链性能。
