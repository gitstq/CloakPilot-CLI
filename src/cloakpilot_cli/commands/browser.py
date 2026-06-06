"""🌐 浏览器操控命令."""

import asyncio
from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from cloakpilot_cli.core.fingerprint import FingerprintManager
from cloakpilot_cli.core.stealth_browser import StealthBrowser

app = typer.Typer(name="browser", help="🌐 浏览器操控命令")
console = Console()


@app.command(name="launch")
def launch_browser(
    url: Optional[str] = typer.Option(None, "--url", "-u", help="启动后打开的URL"),
    headless: bool = typer.Option(True, "--headless/--no-headless", help="无头模式"),
    profile: Optional[str] = typer.Option(None, "--profile", "-p", help="使用的指纹配置ID"),
    proxy: Optional[str] = typer.Option(None, "--proxy", help="代理服务器"),
    screenshot: bool = typer.Option(False, "--screenshot", "-s", help="保存截图"),
    wait: int = typer.Option(3, "--wait", "-w", help="等待时间(秒)"),
) -> None:
    """🚀 启动隐形浏览器."""
    async def _launch() -> None:
        fp_manager = FingerprintManager()

        if profile:
            fingerprint = fp_manager.load_fingerprint(profile)
            if not fingerprint:
                console.print(f"[red]❌ 指纹配置不存在: {profile}[/red]")
                raise typer.Exit(1)
        else:
            fingerprint = fp_manager.generate_fingerprint()
            fp_manager.save_fingerprint(fingerprint)
            console.print(f"[green]✅ 已生成新指纹: {fingerprint.id}[/green]")

        browser = StealthBrowser(
            fingerprint=fingerprint,
            headless=headless,
            proxy=proxy,
        )

        try:
            await browser.launch()
            page = await browser.new_page()

            if url:
                console.print(f"[blue]🌐 正在访问: {url}[/blue]")
                await page.goto(url, wait_until="networkidle", timeout=30000)
                console.print("[green]✅ 页面加载完成[/green]")

                if wait > 0:
                    await asyncio.sleep(wait)

                title = await page.title()
                console.print(f"[blue]📄 页面标题: {title}[/blue]")

                if screenshot:
                    screenshot_dir = Path("screenshots")
                    screenshot_dir.mkdir(exist_ok=True)
                    screenshot_path = screenshot_dir / f"{Path(url).name or 'page'}_{asyncio.get_event_loop().time():.0f}.png"
                    await page.screenshot(path=str(screenshot_path), full_page=True)
                    console.print(f"[green]📸 截图已保存: {screenshot_path}[/green]")
            else:
                console.print("[yellow]⚠️ 未指定URL，浏览器已启动[/yellow]")
                await asyncio.sleep(wait)

            await browser.close()

        except Exception as e:
            console.print(f"[red]❌ 错误: {e}[/red]")
            raise typer.Exit(1)

    asyncio.run(_launch())


@app.command(name="screenshot")
def take_screenshot(
    url: str = typer.Argument(..., help="目标URL"),
    output: Optional[str] = typer.Option(None, "--output", "-o", help="输出文件路径"),
    full_page: bool = typer.Option(True, "--full-page/--viewport", help="是否截取完整页面"),
    profile: Optional[str] = typer.Option(None, "--profile", "-p", help="使用的指纹配置ID"),
    wait: int = typer.Option(2, "--wait", "-w", help="页面加载后等待时间(秒)"),
) -> None:
    """📸 截取网页截图."""
    async def _screenshot() -> None:
        fp_manager = FingerprintManager()
        fingerprint = fp_manager.load_fingerprint(profile) if profile else fp_manager.generate_fingerprint()

        browser = StealthBrowser(fingerprint=fingerprint)

        try:
            await browser.launch()
            page = await browser.new_page()
            await page.goto(url, wait_until="networkidle", timeout=30000)

            if wait > 0:
                await asyncio.sleep(wait)

            screenshot_dir = Path("screenshots")
            screenshot_dir.mkdir(exist_ok=True)

            if output:
                screenshot_path = Path(output)
            else:
                screenshot_path = screenshot_dir / f"{Path(url).name or 'page'}_{asyncio.get_event_loop().time():.0f}.png"

            await page.screenshot(path=str(screenshot_path), full_page=full_page)
            console.print(f"[green]✅ 截图已保存: {screenshot_path}[/green]")

            await browser.close()

        except Exception as e:
            console.print(f"[red]❌ 错误: {e}[/red]")
            raise typer.Exit(1)

    asyncio.run(_screenshot())


@app.command(name="pdf")
def export_pdf(
    url: str = typer.Argument(..., help="目标URL"),
    output: Optional[str] = typer.Option(None, "--output", "-o", help="输出PDF路径"),
    profile: Optional[str] = typer.Option(None, "--profile", "-p", help="使用的指纹配置ID"),
) -> None:
    """📄 导出网页为PDF."""
    async def _pdf() -> None:
        fp_manager = FingerprintManager()
        fingerprint = fp_manager.load_fingerprint(profile) if profile else fp_manager.generate_fingerprint()

        browser = StealthBrowser(fingerprint=fingerprint)

        try:
            await browser.launch()
            page = await browser.new_page()
            await page.goto(url, wait_until="networkidle", timeout=30000)

            pdf_dir = Path("screenshots")
            pdf_dir.mkdir(exist_ok=True)

            if output:
                pdf_path = Path(output)
            else:
                pdf_path = pdf_dir / f"{Path(url).name or 'page'}_{asyncio.get_event_loop().time():.0f}.pdf"

            await page.pdf(
                path=str(pdf_path),
                format="A4",
                print_background=True,
                margin={"top": "20px", "right": "20px", "bottom": "20px", "left": "20px"},
            )
            console.print(f"[green]✅ PDF已导出: {pdf_path}[/green]")

            await browser.close()

        except Exception as e:
            console.print(f"[red]❌ 错误: {e}[/red]")
            raise typer.Exit(1)

    asyncio.run(_pdf())
