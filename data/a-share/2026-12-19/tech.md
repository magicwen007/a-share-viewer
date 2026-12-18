---
title: 科技巨头动态简报 2026-12-19
digest: 芯片管制从「卖不卖」升级到「装在哪、能不能远程关停」：美国拟数周内出台位置验证规则，华为则把 2027 年 AI 芯片目标翻倍至 200 万颗以上，却卡在 HBM 内存上。
---

# 科技巨头动态简报 2026-12-19

芯片管制从「卖不卖」升级到「装在哪、能不能远程关停」：美国拟数周内出台位置验证规则，华为则把 2027 年 AI 芯片目标翻倍至 200 万颗以上，却卡在 HBM 内存上。

## 今日速览

- 美国拟强制芯片位置验证、流入中国自动变砖，H200 已许可售华 12.7 万颗
- 华为 2027 年 AI 芯片目标超 200 万颗，国内 HBM 仅够支撑约 80 万颗
- Anthropic 公布 270 条 AI 生物学猜想，悬赏最高 1 亿美元请科学家验证

## 最重要的变化

**美国芯片管制升级：位置验证加远程变砖，规则数周内出台** `格局变化`
事实：美国商务部长卢特尼克 12 月 17 日在参议院银行委员会作证称，商务部正起草规则，要求芯片厂商内置类似 GPS 的位置验证软件，芯片一旦流入中国须自动关停变砖，规则预计数周至一个月内发布；他同时披露，英伟达已获许可向中国企业售出约 12.7 万颗 H200，限于社交、电商等非军事用途。规则文本、适用产品与生效日期尚未公布。[来源](https://www.wsj.com/livecoverage/howard-lutnick-senate-hearing-nvidia-testimony/card/u-s-allowed-nvidia-to-sell-127-000-chips-to-china-5OLPPA3XmKgjWr5BkBHx) [来源](https://chipdispatch.com/articles/127-000-h200s-went-to-china-lutnick-says-as-u-s-plans-tracking)
意义：出口管制的控制点从发货前审批后移到芯片运行环节，合规从一次性许可变成全生命周期监控，误判关停的风险也随之而来。

**华为 2027 年 AI 芯片目标翻倍至 200 万颗以上，HBM 成最大瓶颈** `方向与重大动作` `未证实`
事实：路透 12 月 18 日援引三位知情人士称，华为已向供应商下达 2027 年出货超 200 万颗 AI 芯片的规划指引，约为今年 100 万颗以上的两倍，意在抢英伟达在中国市场的份额；但长鑫存储 11 月量产的 HBM3E 良率约 40%，摩根士丹利估计国内 HBM3E 供应 2027 年仅够支撑约 80 万颗加速器，华为已要求部分客户自备 HBM，部分产品可能退回 HBM2/2E 甚至 LPDDR5。华为与英伟达均未置评。[来源](https://srnnews.com/exclusive-huawei-targets-over-2-million-ai-chips-in-2027-but-memory-shortage-threatens-goal-sources-say/)
意义：国产算力的天花板不在逻辑芯片而在内存，200 万颗目标与 80 万颗的内存供给之间，差的是整条 HBM 产业链的爬坡速度。

**Anthropic 公布 270 条 AI 生物学猜想，最高 1 亿美元悬赏验证** `重要产品与技术`
事实：Anthropic 12 月 17 日上线开放目录「Claude Conjectures」，收录 270 条由 Claude 智能体从公开基因组与蛋白质数据中挖出、经人类科学家筛选的生物学判断，包括一类新的 RNA 引导 DNA 切割酶 FRIDGE；公司称已有 4 条获初步实验室支持，其余均未经实验确认。同时设立最高 1 亿美元资助计划，每条猜想一个名额，入选项目得 12 万美元现金加 10 万美元 Claude 额度，2027 年 1 月首周开始评审，结果须在六个月内公开，包括证伪的。[来源](https://www.nature.com/articles/d41586-026-04156-y)
意义：前沿实验室开始把「AI 提假设、人类做实验」做成公开流水线，270 条里最终活下来几条，将是 AI 科研能力最硬的一次实测。

**Meta 拟 2027 年上半年推 Muse 企业版，WhatsApp 向第三方智能体开放** `方向与重大动作` `未证实`
事实：The Information 12 月 17 日援引 Meta 首席产品官克里斯·考克斯的内部备忘录称，Meta 计划 2027 年上半年面向大型企业推出 Muse for Enterprise，由埃森哲、德勤、IBM 等咨询商协助落地，并组建专门的 AI 产品销售团队；备忘录还提出 WhatsApp 先接入 Muse 与 Meta AI、再向第三方商业智能体开放订位下单等服务，2027 年另训一款对标行业领先水平的新模型。功能与定价未披露，Meta 未确认。[来源](https://live.euronext.com/en/financial-news/meta-plans-enterprise-version-muse-ai-assistant-first-half-2027-information-reports)
意义：Meta 的 AI 变现从广告和消费者助手转向企业订阅与 WhatsApp 商业入口，直接进入微软、谷歌的企业腹地。

**OpenAI 发布 GPT-Live-1.2，语音对话能同时看摄像头与屏幕** `重要产品与技术`
事实：OpenAI 12 月 18 日发布全双工模型 GPT-Live-1.2，能同时听、说并处理实时视频画面，成为 ChatGPT Plus、Pro、Business、Enterprise 的默认语音模型，iOS 与安卓端支持直播画面与屏幕共享，免费用户用轻量版 Quip；API 同步开放，音频每分钟 0.05 美元、带视频 0.07 美元。公司称其在五项视频与五项语音评测中各有四项领先或并列第一，同时提醒快速动作、小字仍可能看漏看错。[来源](https://techcrunch.com/2026/12/18/openai-adds-live-video-chat-to-chatgpt/)
意义：语音助手从一问一答变成「边看边聊」的实时陪伴，入口形态的变化可能比模型分数更影响使用习惯。

## 其他值得知道

- **微软把后量子加密期限提前两年。** 12 月 18 日宣布关键产品与服务迁至混合后量子密码的目标由 2029 年提前至 2027 年底，理由是 AI 可能先于量子计算机攻破现有加密；同时加入 Linux 基金会后量子密码联盟，详细路线图 2027 年 1 月下旬公布。[来源](https://www.reuters.com/technology/microsoft-speeds-up-post-quantum-encryption-overhaul-after-nsa-warning-ai-2026-12-18/)
- **宁德时代起诉美国国防部。** 12 月 17 日晚向华盛顿联邦法院提诉，要求撤销其「中国军方关联企业」认定，称公司专注民用电池、与军方无持股控制关系，认定已导致多家美国车企与能源企业终止或放弃合作；其在美约有 300 名员工。[来源](https://www.ctee.com.tw/news/20261218700944-430804)
- **美国众议院通过中国联网汽车禁令法案。** 12 月 17 日以 405 票对 7 票通过，参议院此前已一致通过，法案将把搭载中国通信软件的联网汽车排除在美国市场之外至少至 2042 年，现送总统签署，比亚迪等中国车企在受影响之列。[来源](https://www.ad-hoc-news.de/boerse/news/corporate-news/byd-company-stock-faces-us-risk-as-house-passes-2042-bill/70685551)
