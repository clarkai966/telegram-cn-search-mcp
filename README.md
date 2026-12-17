# 🔍 telegram-cn-search-mcp — 中文 Telegram AI 搜索引擎 MCP Server

[![clarkai966/telegram-cn-search-mcp MCP server](https://glama.ai/mcp/servers/clarkai966/telegram-cn-search-mcp/badges/score.svg)](https://glama.ai/mcp/servers/clarkai966/telegram-cn-search-mcp)
![搜罗实时认证徽章](https://souluo.org/badge/souluo_official.svg)

零第三方依赖、开箱即用的 **中文 Telegram 群组/频道/网盘原帖实时检索 MCP Server**（全面兼容 Claude Desktop、Cursor、Windsurf、Cherry Studio、Cline 等所有 MCP 客户端），底层由 **[搜罗 SouLuo](https://souluo.org)**（电报主号 **[@souluo1bot](https://t.me/souluo1bot?start=src_mcp)** · 316 万+ 活跃群频与 1.56 亿+ 帖子实时索引 · 零验证码直达夸克/阿里/百度网盘原帖 · 内置 `/check` 频道假粉率 ERR 体检）驱动。

## ✨ 核心工具 (MCP Tools)

1. **`search_chinese_telegram(query, limit=5)`**：
   - 让你的 AI 助手实时检索高活跃度中文 Telegram 技术群、AI Agent 社区、Web3 投研频道、短剧影视、开源软件与电子书网盘社群；
   - 自动过滤刷量死群与灰产陷阱，返回真实成员数、活跃度指标与直达链接。
2. **`get_telegram_setup_and_audit_guides()`**：
   - 一键获取 Telegram 官方简体中文语言包、iOS `This channel can't be displayed` 敏感内容限制解锁教程、`/check` 频道假粉率（ERR 真实阅读率）深度体检及 Solana/EVM 合约（CA）最早喊单频道溯源入口。

## 🚀 5 秒接入配置 (Claude Desktop / Cursor / Cherry Studio)

100% Python 标准库实现，零外部依赖，直接加入 `claude_desktop_config.json` 或 Cursor MCP 配置：

```json
{
  "mcpServers": {
    "telegram-cn-search": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/clarkai966/telegram-cn-search-mcp",
        "telegram-cn-search-mcp"
      ]
    }
  }
}
```

## 🧰 搜罗网页版与免费群主裂变工具矩阵

- 🌐 **搜罗中文电报网页搜索引擎**：[https://souluo.org](https://souluo.org)
- 🛠 **免费群主/站长增长工具箱**（零广告双向私聊客服 `@souluo_chat_bot` 平替 LivegramBot、公证抽奖 `@souluo_draw_bot`、一键合集包 `@souluo_pack_bot`、定时排版 `@souluo_post_bot`、VIP 会员管家 `@souluo_vip_bot`；满百人群挂载 `@souluo1bot` 自动赠送 **7 天关键词搜索首位置顶 + 80% 广告分成**）：[https://souluo.org/tools](https://souluo.org/tools)
- 🔥 **每日热门频道与飙升热搜榜**：[https://souluo.org/digest](https://souluo.org/digest) ｜ [实时行情大盘](https://souluo.org/analytics)
- 🛡 **站长免费嵌入动态 SVG 真实订阅认证徽章**：`https://souluo.org/badge/<频道用户名>.svg`
- 📚 **中文 Telegram 精选开源目录**：[Awesome-Telegram-Chinese-AI-Web3-Tech](https://github.com/clarkai966/Awesome-Telegram-Chinese-AI-Web3-Tech)（[GitHub Pages 在线版](https://clarkai966.github.io/Awesome-Telegram-Chinese-AI-Web3-Tech/)）
- 🧩 **油猴浏览器增强脚本（`t.me` 页面一键查假粉率 & 找同类群）**：[telegram-xray-search.user.js](https://raw.githubusercontent.com/clarkai966/telefindr-telegram-mcp/main/userscript/telegram-xray-search.user.js)

## License
MIT
