"""Zero-dependency standard-library MCP Server for Chinese Telegram Search (SouLuo @souluo1bot)."""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

DEFAULT_API_BASE = os.getenv(
    "SOULUO_API_BASE",
    "https://tgsousou-nl1.westeurope.cloudapp.azure.com",
).rstrip("/")
BOT_CTA = "https://t.me/souluo1bot?start=src_mcp"

TOOLS = [
    {
        "name": "search_chinese_telegram",
        "description": (
            "Search verified Chinese Telegram groups and channels across 540,000+ indexed "
            "communities (AI, LLM, coding, Web3/crypto, news, ebooks, open-source tools)."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Chinese or English search keyword (e.g. 'AI Agent', 'Python', 'Web3', '量化').",
                },
                "limit": {
                    "type": "integer",
                    "description": "Number of top preview channels/groups to return (1-8, default 5).",
                    "default": 5,
                },
            },
            "required": ["query"],
        },
    },
    {
        "name": "get_telegram_setup_and_audit_guides",
        "description": (
            "Return official Telegram Simplified Chinese language pack link, iOS 'This channel "
            "can\'t be displayed' unlock steps, channel fake-follower (/check) audit & CA trace entry."
        ),
        "inputSchema": {"type": "object", "properties": {}},
    },
]


def _run_search(query: str, limit: int = 5) -> str:
    q = (query or "").strip()
    if not q:
        return "请提供搜索关键词（query）。"
    capped = max(1, min(int(limit or 5), 8))
    params = urllib.parse.urlencode({"q": q, "limit": capped})
    url = f"{DEFAULT_API_BASE}/api/public/search?{params}"
    req = urllib.request.Request(url, headers={"User-Agent": "telegram-cn-search-mcp/0.1.0"})
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except (urllib.error.URLError, ValueError) as exc:
        return (
            f"远程预览接口暂忙（{type(exc).__name__}）。"
            f"请直接在 Telegram 打开搜罗主引擎检索全量 54 万+ 中文库：{BOT_CTA}"
        )

    items = data.get("results") or []
    if not items:
        return (
            f"公开精选预览未命中「{q}」，全量 54万+ 群频与 4,400万+ 帖子（含网盘直链/合约溯源）"
            f"请直接在 Telegram 打开 @souluo1bot 深度检索：{BOT_CTA}"
        )

    lines = [f"### 🔍 中文 Telegram 社群检索预览：「{data.get('query', q)}」
"]
    for idx, item in enumerate(items, 1):
        lines.append(
            f"{idx}. **{item['title']}** ({item['username']} · {item['members']:,} 成员)
"
            f"   - 简介：{item.get('description') or '活跃中文公开社群'}
"
            f"   - 直达：{item['telegram_url']}"
        )
    lines.append(
        f"
---
💡 **检索全量 54 万+ 中文群频、4,400 万+ 夸克/百度网盘原帖、"
        f"`/check` 频道假粉率体检及币圈合约 CA 首发溯源**：[打开 @souluo1bot]({BOT_CTA})"
    )
    return "\n".join(lines)


def _guides_markdown() -> str:
    return (
        "### 📱 Telegram 中文生态常用工具与解锁指南\n\n"
        f"- 🔍 **54万+ 中文群频与网盘实时搜索引擎**：[@souluo1bot]({BOT_CTA})（防失联备号 `@souluo6bot`）\n"
        "- 🇨🇳 **官方简体中文语言包直装**：https://t.me/setlanguage/zh-hans-beta （备份频道 `@zh_hans_pack_guide`）\n"
        "- 🔓 **iOS 提示 `This channel can\'t be displayed` 解锁**：浏览器登录 https://web.telegram.org/ "
        "→ `Settings -> Privacy and Security -> 开启 Disable filtering`（图文教程 `@ios_sensitive_unlock`）\n"
        "- 🛡 **频道假粉率与改名黑历史体检**：在 `@souluo1bot` 发送 `/check @频道用户名`\n"
        "- 🪙 **链上合约 CA 首发时间线溯源**：在 `@souluo1bot` 直接发送 `0x...` 或 Solana 合约地址"
    )


def _handle_rpc(msg: dict) -> dict | None:
    method = msg.get("method")
    msg_id = msg.get("id")
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": msg_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "telegram-cn-search-mcp", "version": "0.1.0"},
            },
        }
    if method and method.startswith("notifications/"):
        return None
    if method == "ping":
        return {"jsonrpc": "2.0", "id": msg_id, "result": {}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": msg_id, "result": {"tools": TOOLS}}
    if method == "tools/call":
        params = msg.get("params") or {}
        name = params.get("name")
        args = params.get("arguments") or {}
        if name == "search_chinese_telegram":
            text = _run_search(str(args.get("query") or ""), int(args.get("limit") or 5))
        elif name == "get_telegram_setup_and_audit_guides":
            text = _guides_markdown()
        else:
            return {
                "jsonrpc": "2.0",
                "id": msg_id,
                "error": {"code": -32601, "message": f"Unknown tool: {name}"},
            }
        return {
            "jsonrpc": "2.0",
            "id": msg_id,
            "result": {"content": [{"type": "text", "text": text}]},
        }
    if msg_id is not None:
        return {
            "jsonrpc": "2.0",
            "id": msg_id,
            "error": {"code": -32601, "message": f"Method not found: {method}"},
        }
    return None


def main() -> None:
    for raw in sys.stdin:
        line = raw.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except ValueError:
            continue
        reply = _handle_rpc(msg)
        if reply is not None:
            sys.stdout.write(json.dumps(reply, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
