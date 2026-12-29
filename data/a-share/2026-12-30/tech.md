---
title: 科技巨头动态简报 2026-12-30
digest: 过去一天的主题是前沿 AI 的「护栏」：谷歌承认 Gemini 代码被窃、五位 AI 掌门人被排上国会听证席、Anthropic 撤下未告知的设备检查；商业侧，OpenAI 被曝收入增速放缓，万亿美元上市叙事承压。
---

# 科技巨头动态简报 2026-12-30

过去一天的主题是前沿 AI 的「护栏」：谷歌承认 Gemini 代码被窃、五位 AI 掌门人被排上国会听证席、Anthropic 撤下未告知的设备检查；商业侧，OpenAI 被曝收入增速放缓，万亿美元上市叙事承压。

## 今日速览

- 谷歌披露 Gemini 4 两款模型代码在圣诞期间被窃，是否含权重未说明
- 五位 AI 公司 CEO 定于 2 月 9 日赴国会就 AI 安全作证
- OpenAI 被曝四季度未达内部收入目标，年化收入约 500 亿美元停滞

## 最重要的变化

**谷歌承认 Gemini 代码被窃，权重是否外泄仍是未知数** `格局变化`
事实：谷歌 12 月 29 日披露，攻击者 12 月 24 日至 25 日利用涉及员工凭证的漏洞，闯入独立的云端测试环境，复制了 Gemini 4 Hydrogen 与 Carbon 两个版本的代码；Alphabet 同日向美国证监会提交重大网络安全事件报告。谷歌称未发现模型被篡改、内部人员参与，或客户、用户、训练数据被访问，也未见其他未发布模型受波及，但没有说明被窃代码量及是否包括模型权重。[来源](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)
意义：这是头部 AI 实验室首次公开确认模型代码被窃，测试环境与员工凭证成为新的防线短板；权重在不在其中，决定这是情报损失还是能力外溢。

**五位 AI 掌门人同席国会，2 月 9 日谈可执行护栏** `格局变化`
事实：美国众议院能源与商业委员会候任主席 Frank Pallone 12 月 29 日宣布，OpenAI 的 Sam Altman、Anthropic 的 Dario Amodei、谷歌的 Sundar Pichai、Meta 的 Mark Zuckerberg 与 SpaceX 的 Elon Musk 将于 2027 年 2 月 9 日就 AI 安全作证；民主党将接管国会，Pallone 称要建立「强有力、可执行的护栏」。参议院方面同日表示还将邀请这五人加微软 CEO Satya Nadella 谈 AI 对就业与公共健康的风险。[来源](https://www.fastcompany.com/91664490/ai-congress-hearing-amodei-zuckerberg-altman-musk-democrat)
意义：新国会首场科技听证就押在 AI 安全上，自愿承诺向立法规则过渡的窗口打开，五家立场是否一致将直接影响法案形状。

**OpenAI 被曝未达四季度收入目标，烧钱与上市估值被摆上桌** `方向与重大动作` `未证实`
事实：《金融时报》12 月 28 日援引知情人士报道，OpenAI 年化收入今夏达到约 500 亿美元后增速放缓，四季度未达内部目标，最新季度现金消耗约 135 亿美元，同时背着到 2030 年约 6000 亿美元的算力与基础设施承诺；公司目标仍是 2027 年上半年上市，最新一轮融资寻求约 1.25 万亿美元估值。OpenAI 未公开确认上述数字，四季度到 12 月 31 日才结束。[来源](https://compound.ie/news/openai-missed-fourth-quarter-sales-target-what-it-means/)
意义：500 亿美元年化收入仍是巨量，但若增速停滞而算力账单照付，上市定价要讲的故事就从增长切换为变现效率。

**Anthropic 撤下未告知的 Claude 设备检查，承认代码范围过宽** `重要产品与技术`
事实：Anthropic 12 月 29 日确认，已关闭 12 月 15 日至 27 日在 Claude 桌面端运行的防欺诈测试「Umber Finch」并删除所收集数据、发布移除代码的更新。该测试覆盖不到 10% 的 Free、Pro、Max、Ultra 个人账户，未涉及 Team 与 Enterprise，收集了设备标识、硬件序列号、CPU/GPU 与磁盘加密状态等信息；公司称未读取对话与文档，并承认所部署代码「比测试所需更宽」。[来源](https://www.macrumors.com/2026/12/29/anthropic-removes-claude-spyware/)
意义：以安全与信任立身的实验室栽在未告知的采集上，提醒所有 AI 客户端：防滥用的边界必须先说清，再动手。

## 其他值得知道

- **AWS 把 OpenAI 的 Codex 智能体循环搬上 Bedrock。** 亚马逊云科技 12 月 28 日推出 Bedrock Managed Agents for OpenAI 预览版，在四个区域开放：推理与会话状态留在 Bedrock，工具执行留在客户自有算力，权限走 AWS IAM 而非 OpenAI 密钥，预览期不另收费。[来源](https://www.pymnts.com/news/artificial-intelligence/2026/aws-and-openai-launch-managed-agents-service/)
- **DeepSeek 一家占 OpenRouter 周调用量过半。** 平台 12 月 21 日至 27 日总调用量 280 万亿词元，DeepSeek 三个 V4.1 Flash 版本合计 157.5 万亿、占 56.3%，腾讯混元 Hy4.1 Flash 新上榜即居第三；中国模型合计调用量已连续 35 周超过美国模型。注意这只是聚合平台口径，不含各家直连 API。[来源](https://finance.sina.cn/2026-12-28/detail-inkfrzym5292542.d.html)
- **SpaceX 申请月球通信星座 Lunarlink。** 公司 12 月 29 日向美国联邦通信委员会提交申请，拟发射并运营为月面与地月航行航天器提供大容量通信的卫星星座，细节尚未披露。[来源](https://www.reuters.com/business/media-telecom/spacex-seeks-us-approval-lunarlink-moon-network-2026-12-29/)
