"""🥷 隐形模式管理命令."""

import asyncio
from typing import Optional

import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from cloakpilot_cli.core.fingerprint import FingerprintManager

app = typer.Typer(name="stealth", help="🥷 隐形模式管理")
console = Console()


@app.command(name="generate")
def generate_fingerprint(
    name: Optional[str] = typer.Option(None, "--name", "-n", help="指纹名称"),
    platform: Optional[str] = typer.Option(None, "--platform", "-p", help="平台 (win/mac/linux)"),
    save: bool = typer.Option(True, "--save/--no-save", help="是否保存"),
) -> None:
    """🎭 生成新的浏览器指纹."""
    fp_manager = FingerprintManager()
    fingerprint = fp_manager.generate_fingerprint(name=name, platform=platform)

    if save:
        fp_manager.save_fingerprint(fingerprint)

    console.print(Panel.fit(
        f"[bold green]🎭 指纹生成成功[/bold green]\n\n"
        f"ID: [cyan]{fingerprint.id}[/cyan]\n"
        f"名称: [yellow]{fingerprint.name}[/yellow]\n"
        f"平台: [blue]{fingerprint.navigator.platform}[/blue]\n"
        f"User-Agent: [dim]{fingerprint.navigator.user_agent[:80]}...[/dim]\n"
        f"时区: [magenta]{fingerprint.timezone.timezone}[/magenta]\n"
        f"WebGL: [green]{fingerprint.webgl.renderer}[/green]\n"
        f"屏幕: [blue]{fingerprint.screen.width}x{fingerprint.screen.height}[/blue]",
        title="CloakPilot Fingerprint",
        border_style="green"
    ))


@app.command(name="list")
def list_fingerprints() -> None:
    """📋 列出所有指纹配置."""
    fp_manager = FingerprintManager()
    fingerprints = fp_manager.list_fingerprints()

    if not fingerprints:
        console.print("[yellow]⚠️ 暂无指纹配置[/yellow]")
        return

    table = Table(title="🎭 指纹配置列表")
    table.add_column("ID", style="cyan", no_wrap=True)
    table.add_column("名称", style="yellow")
    table.add_column("平台", style="blue")
    table.add_column("时区", style="magenta")
    table.add_column("创建时间", style="dim")

    for fp in fingerprints:
        table.add_row(
            fp.id[:20] + "...",
            fp.name,
            fp.navigator.platform,
            fp.timezone.timezone,
            fp.created_at[:19] if fp.created_at else "",
        )

    console.print(table)


@app.command(name="show")
def show_fingerprint(
    fp_id: str = typer.Argument(..., help="指纹ID"),
) -> None:
    """🔍 查看指纹详情."""
    fp_manager = FingerprintManager()
    fingerprint = fp_manager.load_fingerprint(fp_id)

    if not fingerprint:
        console.print(f"[red]❌ 指纹不存在: {fp_id}[/red]")
        raise typer.Exit(1)

    console.print(Panel.fit(
        f"[bold cyan]🔍 指纹详情[/bold cyan]\n\n"
        f"[bold]基本信息:[/bold]\n"
        f"  ID: {fingerprint.id}\n"
        f"  名称: {fingerprint.name}\n"
        f"  创建时间: {fingerprint.created_at}\n\n"
        f"[bold]Navigator:[/bold]\n"
        f"  User-Agent: {fingerprint.navigator.user_agent}\n"
        f"  Platform: {fingerprint.navigator.platform}\n"
        f"  Language: {fingerprint.navigator.language}\n"
        f"  Hardware Concurrency: {fingerprint.navigator.hardware_concurrency}\n"
        f"  Device Memory: {fingerprint.navigator.device_memory}GB\n\n"
        f"[bold]Screen:[/bold]\n"
        f"  Resolution: {fingerprint.screen.width}x{fingerprint.screen.height}\n"
        f"  Device Pixel Ratio: {fingerprint.screen.device_pixel_ratio}\n\n"
        f"[bold]WebGL:[/bold]\n"
        f"  Vendor: {fingerprint.webgl.vendor}\n"
        f"  Renderer: {fingerprint.webgl.renderer}\n\n"
        f"[bold]Timezone:[/bold]\n"
        f"  Timezone: {fingerprint.timezone.timezone}\n"
        f"  Offset: {fingerprint.timezone.timezone_offset}min\n"
        f"  Locale: {fingerprint.timezone.locale}",
        title=f"Fingerprint: {fingerprint.name}",
        border_style="cyan"
    ))


@app.command(name="delete")
def delete_fingerprint(
    fp_id: str = typer.Argument(..., help="指纹ID"),
    force: bool = typer.Option(False, "--force", "-f", help="强制删除"),
) -> None:
    """🗑️ 删除指纹配置."""
    if not force:
        confirm = typer.confirm(f"确定要删除指纹 {fp_id} 吗?")
        if not confirm:
            console.print("[yellow]已取消删除[/yellow]")
            raise typer.Exit()

    fp_manager = FingerprintManager()
    if fp_manager.delete_fingerprint(fp_id):
        console.print(f"[green]✅ 指纹已删除: {fp_id}[/green]")
    else:
        console.print(f"[red]❌ 指纹不存在: {fp_id}[/red]")
        raise typer.Exit(1)
