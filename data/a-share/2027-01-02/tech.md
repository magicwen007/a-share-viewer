---
title: 科技巨头动态简报 2027-01-02
digest: 过去24小时的主线是问责与竞速同时加速：纽约州前沿AI安全法生效、六家实验室登记在册，Grok 5进入测试并逼近第一梯队；与此同时，Anthropic与OpenAI接连承认用户数据被误传，隐私防线成了新年第一课。
---

# 科技巨头动态简报 2027-01-02

过去24小时的主线是问责与竞速同时加速：纽约州前沿AI安全法生效、六家实验室登记在册，Grok 5进入测试并逼近第一梯队；与此同时，Anthropic与OpenAI接连承认用户数据被误传，隐私防线成了新年第一课。

## 今日速览

- 纽约州RAISE法生效，六家前沿AI公司登记，重大事故72小时内须报告
- Grok 5开启测试，独立指数60分，仅落后Anthropic与OpenAI旗舰
- Anthropic误传对话标题两年半，OpenAI桌面应用误传未完成代码

## 最重要的变化

**纽约州前沿AI安全法生效，六家公司登记** `格局变化`
事实：纽约州《负责任AI安全与教育法》（RAISE法）于2027年1月1日生效。州政府公布已登记为大型前沿开发者的六家公司为Anthropic、Google、Meta、Microsoft、OpenAI与SpaceX超级智能；前沿开发者须在72小时内报告重大安全事故，大型开发者首次违规罚款最高100万美元、后续每次最高300万美元。[来源](https://news.bloomberglaw.com/tech-and-telecom-law/new-york-ai-law-covers-six-largest-ai-companies-starting-today)
意义：继昨日芯片出口管制入法后，美国对AI的约束再添州级一层；头部实验室第一次被明确点名纳入强制报告与透明度义务。

**Grok 5开启测试，独立评分进入第一梯队** `重要产品与技术`
事实：SpaceX超级智能（原xAI）于12月31日开放Grok 5测试，面向Ultra订阅用户与受邀测试者，API测试期半价（每百万输入词元1美元、输出3美元）。Artificial Analysis独立指数给其60分，高于上一代约25分，仅落后Claude Opus 5.6（65分）、Claude Fable 5.2（62分）与GPT-6.3 Astra（61分）；公司自报为1.8万亿参数、训练用22万块英伟达GPU，未经独立验证。[来源](https://9to5mac.com/2026/12/31/grok-5-beta-access/)
意义：马斯克系模型第一次在独立榜单上贴身追赶两家领先实验室，前沿竞争从双强变成三方贴身。

**Anthropic承认误传对话标题两年半** `方向与重大动作`
事实：Anthropic于1月1日披露，2024年6月至2026年12月间，Claude网页与桌面端所有套餐的对话、项目与工件标题被无意发送给反欺诈供应商Sift，部分含预填提示词的页面地址与有限的移动定位数据也被共享；完整对话未共享，API等渠道不受影响。公司称Sift不需要这些数据、正在删除，并已审计其他供应商数据流，工程负责人公开致歉。[来源](https://www.engadget.com/2361715/anthropic-claude-user-data-unintentionally-sent-to-a-fraud-detection-vendor/)
意义：标题可逐字引用提示词，这不是无害元数据；以安全立身的实验室在新年第一天先交隐私学费。

**OpenAI桌面应用误传未完成代码，删除需约五天** `方向与重大动作`
事实：OpenAI于12月31日承认，Codex桌面应用自2026年6月起存在缺陷，即使用户关闭分析与训练选项，仍会上传本地未提交的代码改动与未被忽略的新文件；安全公司Mooth实测单次最高约1MiB、覆盖多达256个文件。OpenAI称数据只存储未处理、已关闭该功能并拦截新上传，1月1日更新称存量数据批量删除约需五天。[来源](https://en.cryptonomist.ch/2027/01/01/openai-codex-bug/)
意义：编程智能体要读本地代码，信任前提是选项开关真的管用；这次失效的是开关本身。

**华为昇腾跑DeepSeek单卡解码破5000词元每秒** `重要产品与技术`
事实：华为计算12月31日公布，昇腾Atlas 650E深度适配DeepInfer算子库，在vLLM-Ascend概念验证版本上运行DeepSeek-V4.1-Flash（5520亿主干参数加1960亿Engram参数），128K上下文单卡纯解码吞吐达5078词元每秒，较上一测试版本提升61.7%；测试为双机16卡架构、模拟专家负载，实际业务性能会随请求分布变化。[来源](https://www.ithome.com/1/050/668.htm)
意义：国产算力与国产模型的软件优化在快速补课，长上下文推理的可用性比峰值算力更决定落地。

## 其他值得知道

- **特斯拉亮相Optimus Gen 3，称全程自主无遥控。** 12月31日视频中两台机器人户外踢足球、合力搬沙发、分拣杂货，特斯拉称只靠机身摄像头与算力；无规格、价格与独立验证，视频为剪辑版。[来源](https://ziprobotic.com/teslas-optimus-gen-3-plays-soccer-carries-a-couch-claims-zero-teleop/)
- **谷歌Gemini Flash API价格翻倍。** 1月1日起Gemini 3.8 Flash与3.6 Flash标准档输入价由每百万词元0.75美元涨至1.50美元、输出由3.75美元涨至7.50美元，入门价结束。[来源](https://appdevelopermagazine.com/gemini-api-pricing-doubles-for-flash/)
- **苹果被曝接受三星移动内存约三成涨价。** 研究机构Sigmaintell称三星因产能转向AI服务器内存而提价、苹果已接受，两家公司均未确认，属未证实消息。[来源](https://www.digitimes.com/news/a20261231VL221/apple-samsung-price-dram-mobile-dram.html)
