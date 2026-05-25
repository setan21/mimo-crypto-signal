# MiMo 100T Application — setan21

## Email
Nourazevanya@gmail.com

## AI Tools Used
Hermes Agent, Claude Code

## Model Series
MiMo Series, Claude Series

---

## Project Description (中文)

我构建了一个基于Xiaomi MiMo推理模型的实时加密货币信号分析系统。该系统通过CoinGecko API获取BTC/ETH/SOL/BNB实时市场数据，使用mimo-v2.5-pro模型进行多步骤推理分析（技术指标分析→风险评分→市场情绪判断→交易信号生成），并通过Telegram自动推送分析结果。系统部署于Linux VPS，通过cron定时任务每6小时自动执行一次，实现完全无人值守的智能交易助手。核心痛点是加密货币交易者需要花费数小时手动分析多个币种的图表和数据，而本系统通过AI长链推理将分析时间缩短至秒级，并直接推送可执行的交易信号。

## Project Description (English)

I built a real-time crypto signal analysis system powered by Xiaomi MiMo reasoning model (mimo-v2.5-pro). The system fetches live market data for BTC/ETH/SOL/BNB from CoinGecko API, performs multi-step reasoning analysis (technical indicators → risk scoring → sentiment assessment → signal generation), and delivers analysis via Telegram automatically. Deployed on Linux VPS with cron jobs running every 6 hours for fully autonomous operation. Core problem solved: crypto traders spend hours manually analyzing charts across multiple coins — this system compresses that analysis into seconds via AI long-chain reasoning and delivers actionable trading signals directly.

---

## Proof Materials
- GitHub: https://github.com/setan21/mimo-crypto-signal
- Live data fetch: BTC $77,296 (+0.81%) — verified working
- Architecture: CoinGecko → MiMo (mimo-v2.5-pro) → Telegram
- Automation: Linux cron, 7×24 unmanned
