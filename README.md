# 🔍 telegram-cn-search-mcp — 中文 Telegram 搜索引擎 MCP Server

[![clarkai966/telegram-cn-search-mcp MCP server](https://glama.ai/mcp/servers/clarkai966/telegram-cn-search-mcp/badges/score.svg)](https://glama.ai/mcp/servers/clarkai966/telegram-cn-search-mcp)

零第三方依赖、开箱即用的 **中文 Telegram 群组/频道实时检索 MCP Server**（支持 Claude Desktop、Cursor、Windsurf、Cherry Studio、Cline 等所有 MCP 客户端），底层由 **[搜罗 SouLuo (`@souluo1bot`)](https://t.me/souluo1bot?start=src_mcp)**（零验证直搜高活中文群频与网盘原帖 · 内置 `/check` 频道假粉率体检）提供实时检索驱动。

## ✨ 核心能力 (Tools)

1. **`search_chinese_telegram(query, limit=5)`**：
   - 让你的 AI 助手实时检索高活跃度的中文 Telegram 技术群、AI Agent 社区、Web3 投研频道、开源软件与电子书社群；
   - 自动过滤刷量死群与违规灰产，返回真实订阅人数与直达链接。
2. **`get_telegram_setup_and_audit_guides()`**：
   - 一键获取 Telegram 官方简体中文语言包、iOS `This channel can't be displayed` 敏感限制解锁步骤、`/check` 频道假粉率（ERR 真实阅读率）体检及币圈合约 CA 首发溯源入口。

> 💡 检索全网活跃中文群频库、一键筛选 **夸克/阿里/百度网盘直链** 或查询 **EVM/Solana 合约最早提及频道**，可直接在 Telegram 打开：**[@souluo1bot](https://t.me/souluo1bot?start=src_mcp)**（备用号 `@souluo6bot`）。

## 🚀 5 秒接入配置 (Claude Desktop / Cursor / Cherry Studio)

无需复杂依赖（100% Python 标准库实现），将以下配置加入 `claude_desktop_config.json` 或 Cursor MCP 设置即可：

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

## 🔗 相关开源导航

- 📚 **每日自动更新的纯净中文 Telegram 频道总目录**：[Awesome-Telegram-Chinese-AI-Web3-Tech](https://github.com/clarkai966/Awesome-Telegram-Chinese-AI-Web3-Tech)
- 🌐 **网页版在线目录**：[https://clarkai966.github.io/Awesome-Telegram-Chinese-AI-Web3-Tech/](https://clarkai966.github.io/Awesome-Telegram-Chinese-AI-Web3-Tech/)

## 🧪 Glama MCP Directory & Online Inspector

You can browse this server's tools, check its quality score on the [Glama MCP Servers Directory](https://glama.ai/mcp/servers/@clarkai966/telegram-cn-search-mcp), and test the server online using [MCP Inspector](https://glama.ai/mcp/inspector).
