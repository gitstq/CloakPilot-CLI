"""🚀 CloakPilot-CLI 主入口."""

import asyncio
import sys
from pathlib import Path

import typer
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

from cloakpilot_cli import __version__
from cloakpilot_cli.commands import browser, config, mcp, plugin, profile, session, stealth, test
from cloakpilot_cli.core.config import settings

app = typer.Typer(
    name="cloakpilot",
    help="🕵️ 终端隐形浏览器智能操控引擎",
    no_args_is_help=True,
    rich_markup_mode="rich",
)

console = Console()

# 注册子命令
app.add_typer(browser.app, name="browser", help="🌐 浏览器操控命令")
app.add_typer(stealth.app, name="stealth", help="🥷 隐形模式管理")
app.add_typer(profile.app, name="profile", help="👤 浏览器配置管理")
app.add_typer(session.app, name="session", help="💾 会话管理")
app.add_typer(plugin.app, name="plugin", help="🔌 插件管理")
app.add_typer(config.app, name="config", help="⚙️ 配置管理")
app.add_typer(test.app, name="test", help="🧪 检测测试")
app.add_typer(mcp.app, name="mcp", help="🤖 MCP服务管理")


@app.callback()
def main(
    version: bool = typer.Option(False, "--version", "-v", help="显示版本信息"),
    verbose: bool = typer.Option(False, "--verbose", "-V", help="启用详细日志"),
) -> None:
    """🕵️ CloakPilot-CLI - 专为AI Agent设计的反检测浏览器自动化工具."""
    if version:
        console.print(f"[bold cyan]CloakPilot-CLI[/bold cyan] v{__version__}")
        raise typer.Exit()
    if verbose:
        settings.verbose = True


@app.command(name="tui")
def launch_tui() -> None:
    """🖥️ 启动交互式终端界面."""
    from cloakpilot_cli.tui.app import CloakPilotApp
    app = CloakPilotApp()
    app.run()


@app.command(name="quick")
def quick_start(
    url: str = typer.Argument(..., help="目标URL"),
    headless: bool = typer.Option(True, "--headless/--no-headless", help="无头模式"),
    screenshot: bool = typer.Option(False, "--screenshot", "-s", help="保存截图"),
    wait: int = typer.Option(3, "--wait", "-w", help="页面加载等待时间(秒)"),
) -> None:
    """⚡ 快速启动隐形浏览器访问指定URL."""
    from cloakpilot_cli.core.stealth_browser import StealthBrowser
    from cloakpilot_cli.core.fingerprint import FingerprintManager

    async def _quick() -> None:
        console.print(Panel.fit(
            f"[bold green]🚀 快速启动隐形浏览器[/bold green]\n"
            f"目标: [cyan]{url}[/cyan]\n"
            f"模式: [yellow]{'无头' if headless else '有头'}[/yellow]",
            title="CloakPilot",
            border_style="green"
        ))

        fp_manager = FingerprintManager()
        fingerprint = fp_manager.generate_fingerprint()

        browser = StealthBrowser(
            headless=headless,
            fingerprint=fingerprint,
        )

        try:
            await browser.launch()
            page = await browser.new_page()
            await page.goto(url, wait_until="networkidle", timeout=30000)
            console.print(f"[green]✅ 页面加载成功[/green]")

            if wait > 0:
                await asyncio.sleep(wait)

            title = await page.title()
            console.print(f"[blue]📄 页面标题:[/blue] {title}")

            if screenshot:
                screenshot_path = f"screenshots/{Path(url).name or 'page'}_{asyncio.get_event_loop().time()}.png"
                Path("screenshots").mkdir(exist_ok=True)
                await page.screenshot(path=screenshot_path, full_page=True)
                console.print(f"[green]📸 截图已保存:[/green] {screenshot_path}")

            await browser.close()
            console.print("[green]✅ 任务完成[/green]")

        except Exception as e:
            console.print(f"[red]❌ 错误:[/red] {e}")
            raise typer.Exit(1)

    asyncio.run(_quick())


@app.command(name="init")
def init_project() -> None:
    """🎉 初始化CloakPilot工作目录."""
    dirs = [".cloakpilot", "sessions", "profiles", "screenshots", "logs"]
    for d in dirs:
        Path(d).mkdir(parents=True, exist_ok=True)

    # 创建默认配置
    config_file = Path(".cloakpilot/config.yaml")
    if not config_file.exists():
        config_file.parent.mkdir(parents=True, exist_ok=True)
        config_file.write_text("""# CloakPilot 默认配置
default_headless: true
default_timeout: 30000
stealth_level: high
compliance_mode: true
max_requests_per_minute: 60
""")

    console.print(Panel.fit(
        "[bold green]🎉 CloakPilot 初始化完成![/bold green]\n\n"
        "已创建目录:\n"
        "  📁 .cloakpilot/ - 配置文件\n"
        "  📁 sessions/ - 会话存储\n"
        "  📁 profiles/ - 浏览器配置\n"
        "  📁 screenshots/ - 截图存储\n"
        "  📁 logs/ - 日志文件\n\n"
        "[dim]使用 `cloakpilot --help` 查看所有命令[/dim]",
        title="CloakPilot",
        border_style="green"
    ))


if __name__ == "__main__":
    app()
