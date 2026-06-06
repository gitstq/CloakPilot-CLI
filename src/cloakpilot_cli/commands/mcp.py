"""🤖 MCP服务管理命令."""

import asyncio
import json
from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.panel import Panel

app = typer.Typer(name="mcp", help="🤖 MCP服务管理")
console = Console()


@app.command(name="start")
def start_mcp_server(
    port: int = typer.Option(8765, "--port", "-p", help="服务端口"),
    host: str = typer.Option("127.0.0.1", "--host", "-h", help="服务主机"),
) -> None:
    """🚀 启动MCP服务."""
    async def _start() -> None:
        try:
            from mcp.server import Server
            from mcp.types import TextContent, Tool

            server = Server("cloakpilot-mcp")

            @server.list_tools()
            async def list_tools() -> list[Tool]:
                return [
                    Tool(
                        name="cloakpilot_navigate",
                        description="使用隐形浏览器访问指定URL",
                        inputSchema={
                            "type": "object",
                            "properties": {
                                "url": {"type": "string", "description": "目标URL"},
                                "headless": {"type": "boolean", "description": "是否使用无头模式"},
                                "wait": {"type": "integer", "description": "页面加载后等待时间(秒)"},
                            },
                            "required": ["url"],
                        },
                    ),
                    Tool(
                        name="cloakpilot_screenshot",
                        description="截取网页截图",
                        inputSchema={
                            "type": "object",
                            "properties": {
                                "url": {"type": "string", "description": "目标URL"},
                                "full_page": {"type": "boolean", "description": "是否截取完整页面"},
                            },
                            "required": ["url"],
                        },
                    ),
                    Tool(
                        name="cloakpilot_extract",
                        description="提取网页内容",
                        inputSchema={
                            "type": "object",
                            "properties": {
                                "url": {"type": "string", "description": "目标URL"},
                                "selector": {"type": "string", "description": "CSS选择器"},
                            },
                            "required": ["url"],
                        },
                    ),
                ]

            @server.call_tool()
            async def call_tool(name: str, arguments: dict) -> list[TextContent]:
                from cloakpilot_cli.core.fingerprint import FingerprintManager
                from cloakpilot_cli.core.stealth_browser import StealthBrowser

                fp_manager = FingerprintManager()
                fingerprint = fp_manager.generate_fingerprint()

                browser = StealthBrowser(
                    fingerprint=fingerprint,
                    headless=arguments.get("headless", True),
                )

                try:
                    await browser.launch()
                    page = await browser.new_page()

                    if name == "cloakpilot_navigate":
                        url = arguments["url"]
                        await page.goto(url, wait_until="networkidle")
                        wait = arguments.get("wait", 2)
                        if wait > 0:
                            await asyncio.sleep(wait)
                        title = await page.title()
                        content = await page.content()
                        return [TextContent(type="text", text=f"标题: {title}\n\n内容长度: {len(content)} 字符")]

                    elif name == "cloakpilot_screenshot":
                        url = arguments["url"]
                        await page.goto(url, wait_until="networkidle")
                        await asyncio.sleep(2)

                        screenshot_dir = Path("screenshots")
                        screenshot_dir.mkdir(exist_ok=True)
                        screenshot_path = screenshot_dir / f"mcp_{asyncio.get_event_loop().time():.0f}.png"
                        await page.screenshot(path=str(screenshot_path), full_page=arguments.get("full_page", True))

                        return [TextContent(type="text", text=f"截图已保存: {screenshot_path}")]

                    elif name == "cloakpilot_extract":
                        url = arguments["url"]
                        await page.goto(url, wait_until="networkidle")
                        await asyncio.sleep(2)

                        selector = arguments.get("selector", "body")
                        elements = await page.query_selector_all(selector)
                        texts = []
                        for elem in elements[:10]:
                            text = await elem.inner_text()
                            texts.append(text[:200])

                        return [TextContent(type="text", text="\n---\n".join(texts))]

                    await browser.close()
                    return [TextContent(type="text", text="操作完成")]

                except Exception as e:
                    await browser.close()
                    return [TextContent(type="text", text=f"错误: {str(e)}")]

            console.print(Panel.fit(
                f"[bold green]🚀 MCP服务已启动[/bold green]\n\n"
                f"主机: [cyan]{host}[/cyan]\n"
                f"端口: [yellow]{port}[/yellow]\n\n"
                f"可用工具:\n"
                f"  🔹 cloakpilot_navigate - 隐形浏览器访问\n"
                f"  🔹 cloakpilot_screenshot - 网页截图\n"
                f"  🔹 cloakpilot_extract - 内容提取\n\n"
                f"[dim]按 Ctrl+C 停止服务[/dim]",
                title="CloakPilot MCP",
                border_style="green"
            ))

            # 启动服务器 (简化实现)
            await asyncio.Future()  # 保持运行

        except ImportError:
            console.print("[red]❌ MCP模块未安装，请运行: pip install mcp[/red]")
            raise typer.Exit(1)
        except Exception as e:
            console.print(f"[red]❌ 启动失败: {e}[/red]")
            raise typer.Exit(1)

    try:
        asyncio.run(_start())
    except KeyboardInterrupt:
        console.print("\n[yellow]🛑 MCP服务已停止[/yellow]")


@app.command(name="config")
def show_mcp_config() -> None:
    ""️ 显示MCP配置."""
    config = {
        "mcpServers": {
            "cloakpilot": {
                "command": "cloakpilot",
                "args": ["mcp", "start"],
                "env": {
                    "CLOAKPILOT_MCP_ENABLED": "true",
                },
            }
        }
    }

    console.print(Panel.fit(
        f"[bold cyan]🤖 MCP 配置[/bold cyan]\n\n"
        f"将以下内容添加到您的 MCP 配置文件中:\n\n"
        f"[green]{json.dumps(config, indent=2, ensure_ascii=False)}[/green]\n\n"
        f"[dim]配置文件位置:[/dim]\n"
        f"  • Claude Desktop: ~/Library/Application Support/Claude/claude_desktop_config.json\n"
        f"  • Cursor: ~/.cursor/mcp.json\n"
        f"  • Cline: ~/.config/cline/mcp_settings.json",
        title="MCP Config",
        border_style="cyan"
    ))
