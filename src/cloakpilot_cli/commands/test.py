"""🧪 检测测试命令."""

import asyncio
from typing import Optional

import typer
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.table import Table

from cloakpilot_cli.core.fingerprint import FingerprintManager
from cloakpilot_cli.core.stealth_browser import StealthBrowser

app = typer.Typer(name="test", help="🧪 检测测试")
console = Console()

# 常见的机器人检测测试页面
DETECTION_TESTS = [
    {
        "name": "Bot Detection Test",
        "url": "https://bot.sannysoft.com",
        "description": "综合机器人检测测试",
    },
    {
        "name": "FingerprintJS",
        "url": "https://fingerprintjs.github.io/fingerprintjs/",
        "description": "浏览器指纹检测",
    },
    {
        "name": "CreepJS",
        "url": "https://abrahamjuliot.github.io/creepjs/",
        "description": "高级指纹检测",
    },
    {
        "name": "BrowserLeaks Canvas",
        "url": "https://browserleaks.com/canvas",
        "description": "Canvas指纹检测",
    },
    {
        "name": "BrowserLeaks WebGL",
        "url": "https://browserleaks.com/webgl",
        "description": "WebGL指纹检测",
    },
    {
        "name": "PixelScan",
        "url": "https://pixelscan.net",
        "description": "综合浏览器检测",
    },
]


@app.command(name="detection")
def test_detection(
    profile: Optional[str] = typer.Option(None, "--profile", "-p", help="使用的指纹配置"),
    site: Optional[str] = typer.Option(None, "--site", "-s", help="指定测试站点"),
) -> None:
    """🧪 运行反检测测试."""
    async def _test() -> None:
        fp_manager = FingerprintManager()
        fingerprint = fp_manager.load_fingerprint(profile) if profile else fp_manager.generate_fingerprint()

        browser = StealthBrowser(fingerprint=fingerprint, headless=False)

        try:
            await browser.launch()
            page = await browser.new_page()

            if site:
                tests = [t for t in DETECTION_TESTS if site.lower() in t["name"].lower() or site.lower() in t["url"].lower()]
                if not tests:
                    tests = [{"name": "Custom", "url": site, "description": "自定义测试"}]
            else:
                tests = DETECTION_TESTS[:3]  # 默认测试前3个

            results = []
            for test in tests:
                with Progress(
                    SpinnerColumn(),
                    TextColumn("[progress.description]{task.description}"),
                    console=console,
                ) as progress:
                    task = progress.add_task(f"🧪 测试 {test['name']}...", total=None)

                    try:
                        await page.goto(test["url"], wait_until="domcontentloaded", timeout=30000)
                        await asyncio.sleep(3)

                        # 获取页面标题和基本状态
                        title = await page.title()
                        url = page.url

                        results.append({
                            "name": test["name"],
                            "url": url,
                            "title": title,
                            "status": "✅ 已访问",
                        })

                    except Exception as e:
                        results.append({
                            "name": test["name"],
                            "url": test["url"],
                            "title": "",
                            "status": f"❌ 失败: {str(e)[:50]}",
                        })

            await browser.close()

            # 显示结果
            table = Table(title="🧪 反检测测试结果")
            table.add_column("测试名称", style="cyan")
            table.add_column("页面标题", style="yellow")
            table.add_column("状态", style="green")

            for result in results:
                table.add_row(
                    result["name"],
                    result["title"][:40] if result["title"] else "N/A",
                    result["status"],
                )

            console.print(table)
            console.print("\n[dim]💡 提示: 使用 --site 参数指定特定测试站点[/dim]")

        except Exception as e:
            console.print(f"[red]❌ 测试失败: {e}[/red]")
            raise typer.Exit(1)

    asyncio.run(_test())


@app.command(name="fingerprint")
def test_fingerprint(
    profile: Optional[str] = typer.Option(None, "--profile", "-p", help="使用的指纹配置"),
) -> None:
    """🔍 测试指纹唯一性."""
    fp_manager = FingerprintManager()
    fingerprint = fp_manager.load_fingerprint(profile) if profile else fp_manager.generate_fingerprint()

    console.print(Panel.fit(
        f"[bold cyan]🔍 指纹唯一性分析[/bold cyan]\n\n"
        f"指纹ID: [yellow]{fingerprint.id}[/yellow]\n"
        f"User-Agent长度: [blue]{len(fingerprint.navigator.user_agent)}[/blue]\n"
        f"WebGL Vendor: [magenta]{fingerprint.webgl.vendor}[/magenta]\n"
        f"WebGL Renderer: [green]{fingerprint.webgl.renderer}[/green]\n"
        f"屏幕分辨率: [cyan]{fingerprint.screen.width}x{fingerprint.screen.height}[/cyan]\n"
        f"时区: [yellow]{fingerprint.timezone.timezone}[/yellow]\n"
        f"硬件并发数: [blue]{fingerprint.navigator.hardware_concurrency}[/blue]\n"
        f"设备内存: [magenta]{fingerprint.navigator.device_memory}GB[/magenta]\n\n"
        f"[dim]💡 这些参数的组合决定了浏览器的指纹唯一性[/dim]",
        title="Fingerprint Analysis",
        border_style="cyan"
    ))


@app.command(name="sites")
def list_test_sites() -> None:
    """📋 列出可用测试站点."""
    table = Table(title="🧪 可用检测测试站点")
    table.add_column("名称", style="cyan")
    table.add_column("URL", style="blue")
    table.add_column("描述", style="yellow")

    for test in DETECTION_TESTS:
        table.add_row(test["name"], test["url"], test["description"])

    console.print(table)
