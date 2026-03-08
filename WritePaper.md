# NLLottery Protocol

### A Decentralized Prize-Linked Savings Protocol

Version 1.0
2026

---

# 1. Abstract

PrizeFi 是一种去中心化 **Prize-Linked Savings（奖励型储蓄）协议**。用户可以存入稳定币并获得“彩票票据（Tickets）”。存入的资金将被自动分配到 DeFi 收益协议中，例如 Aave 和 Morpho。

这些资金产生的收益不会直接分配给用户，而是汇集为 **奖池（Prize Pool）**，并通过可验证随机数系统（Chainlink VRF）定期抽奖。

与传统彩票不同，用户可以 **随时提取本金**，因此不会承担本金损失风险。

PrizeFi 将 **储蓄、DeFi收益和娱乐性抽奖**结合在一起，创造了一种新的链上金融体验。

---

# 2. Introduction

传统彩票市场规模巨大，但其期望收益为负。全球彩票市场规模超过 3000 亿美元，但绝大多数参与者会损失资金。

另一方面，传统储蓄虽然安全，但缺乏吸引力和娱乐性。

Prize-Linked Savings 是一种金融创新，其核心理念是：

> 将储蓄产生的利息用于抽奖奖励，而不是平均分配。

在传统金融体系中，这种产品已经存在，例如英国的 **Premium Bonds**。

区块链技术为这种机制提供了新的可能性：

* 智能合约保证透明性
* DeFi 提供收益来源
* 去中心化随机数保证公平

PrizeFi 正是在此背景下诞生。

---

# 3. System Overview

PrizeFi 由以下核心组件组成：

* Prize Pool
* Yield Engine
* Ticket System
* Random Draw Engine
* Sponsor Pools

基本流程如下：

1. 用户存入稳定币（如 USDC）
2. 协议铸造等量 Ticket
3. 资金进入 DeFi 收益策略
4. 收益进入奖池
5. 定期抽奖

用户可以随时提取本金，但在抽奖时必须持有 Ticket 才有资格中奖。

---

# 4. Architecture

NLLottery 的系统架构分为五层：

1. 用户层
2. 应用层
3. 智能合约层
4. 收益策略层
5. 随机数层

用户通过 Web3 钱包（如 Rabby Wallet 或 MetaMask）与协议交互。

智能合约负责：

* 存款
* 提款
* Ticket 发行
* 抽奖

收益策略层负责将资金部署到 DeFi 协议，例如：

* Aave
* Morpho

抽奖系统通过 Chainlink VRF 生成可验证随机数，保证公平性。

---

# 5. Prize Pools

Prize Pool 是协议的核心组件。

所有用户存入资金产生的收益都会进入奖池。

NLLottery 支持多层奖池结构，例如：

* Grand Prize
* Medium Prize
* Small Prize

这种设计可以提高中奖人数，从而增强用户参与体验。

例如：

如果奖池为 10,000 USDC：

* 1 个大奖：5000 USDC
* 10 个二等奖：300 USDC
* 100 个小奖：20 USDC

---

# 6. Yield Generation

NLLottery 的收益来自 DeFi 借贷市场。

资金将被部署到成熟协议，例如：

* Aave
* Morpho

这些协议为稳定币提供 3%–8% 的年化收益。

例如：

如果 TVL 为 10M USDC，年化收益为 5%，则每年产生：

500,000 USDC

这些收益将被用于奖池。

---

# 7. Randomness and Fairness

公平性是 NLLottery 的关键。

传统随机数（例如 block hash）容易被操控，因此 NLLottery 使用：

Chainlink VRF

该系统提供：

* 可验证随机数
* 防止操纵
* 公开透明

抽奖过程：

1. 请求随机数
2. VRF 返回随机值
3. 根据 Ticket 数量计算中奖者

---

# 8. Sponsor Pools

Sponsor Pool 是 NLLottery 的创新机制。

赞助者可以存入资金，但不参与抽奖。

其资金产生的收益全部进入奖池。

赞助者可能包括：

* DAO Treasury
* Web3 项目
* 品牌营销活动

Sponsor Pools 可以显著增加奖池规模。

---

# 9. Tokenomics

NLLottery 发行治理代币 **PRIZE**。

PRIZE 的用途包括：

* 治理
* 奖池奖励
* 手续费折扣
* 中奖概率增强

Token 分配：

* 40% 社区激励
* 20% 团队
* 15% 投资者
* 15% DAO Treasury
* 10% 流动性

代币释放周期为 4 年。

---

# 10. Security

NLLottery 将安全性作为最高优先级。

安全措施包括：

* 智能合约审计
* 存款锁定周期
* 防止闪电贷攻击
* 可升级治理

此外，协议将与专业安全机构合作进行代码审计。

---

# 11. Governance

PRIZE Token 持有者可以参与协议治理。

治理决策包括：

* 奖池结构
* 收益策略
* 协议费用
* 新链部署

治理通过链上投票实现。

---

# 12. Roadmap

阶段一：MVP Launch

部署核心合约并上线基础 Prize Pools。

阶段二：生态扩展

引入 Sponsor Pools 和 NFT Boost 机制。

阶段三：多链扩展

部署到多个 L2 网络，例如：

* Base
* Arbitrum

阶段四：DAO Governance

完全去中心化治理。

---

# 13. Conclusion

NLLottery 将储蓄、DeFi 收益和娱乐性抽奖结合，创造了一种新的金融模式。

通过利用 DeFi 收益和去中心化技术，PrizeFi 提供了一种：

* 无损本金
* 透明公平
* 具有娱乐性的储蓄方式

随着 DeFi 的发展，Prize-Linked Savings 有潜力成为下一代金融产品。
