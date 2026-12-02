# 统一仓库版本控制规范

## 1. 当前统一工作分支

- 当前唯一推荐工作分支：VALOR-v1
- 统一整合提交：cfa5449f3b52e2d4c1c423522f937cd33116cd63
- 整合来源分支：work/unified-data-trading-20261202，PR #2 已合并，分支保留用于追溯。
- 原始分支 feature/system-integration-v1、main 和 master 保留，不直接删除。

VALOR-v1 与 feature/system-integration-v1 没有共同 Git 历史。统一时采用文件级选择和复制，随后通过 PR #2 合并到 VALOR-v1。原始分支和原始提交均保留。

仓库默认分支目前仍为 master。管理员需要在 GitHub Settings → General → Default branch 中将默认分支改为 VALOR-v1，之后新克隆仓库才会默认使用统一版本。在该设置完成前，开发者必须显式切换到 VALOR-v1。

## 2. 设计依据

当前统一设计依据：
- docs/UNIFIED_ARCHITECTURE.md
- docs/DATA_TRANSACTION_MODEL.md
- docs/ECONOMIC_MODEL.md
- docs/INTEGRATION_STATUS.md
- docs/EXPERIMENT_PLAN.md

旧 VALOR 冻结规范保留为历史参考。修改总体设计时必须同步记录设计决策。

## 3. 工作分支策略

- 日常开发和实验直接基于 VALOR-v1。
- 较大的功能工作从 VALOR-v1 建立短期功能分支。
- 完成代码审查和测试后，通过 Pull Request 合并回 VALOR-v1。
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
- 不得在仓库脚本、测试或实验中使用 /tmp；中间结果统一放在 .work/。
