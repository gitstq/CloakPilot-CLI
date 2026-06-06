"""👤 浏览器配置管理命令."""

import json
from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

app = typer.Typer(name="profile", help="👤 浏览器配置管理")
console = Console()


@app.command(name="create")
def create_profile(
    name: str = typer.Argument(..., help="配置名称"),
    fingerprint: Optional[str] = typer.Option(None, "--fingerprint", "-f", help="关联的指纹ID"),
    proxy: Optional[str] = typer.Option(None, "--proxy", "-p", help="代理配置"),
) -> None:
    """🆕 创建新的浏览器配置."""
    profiles_dir = Path("profiles")
    profiles_dir.mkdir(exist_ok=True)

    profile_data = {
        "name": name,
        "fingerprint": fingerprint,
        "proxy": proxy,
        "created_at": __import__('datetime').datetime.now().isoformat(),
    }

    profile_file = profiles_dir / f"{name}.json"
    profile_file.write_text(json.dumps(profile_data, indent=2, ensure_ascii=False))

    console.print(Panel.fit(
        f"[bold green]✅ 配置创建成功[/bold green]\n\n"
        f"名称: [cyan]{name}[/cyan]\n"
        f"指纹: [yellow]{fingerprint or '默认'}[/yellow]\n"
        f"代理: [blue]{proxy or '无'}[/blue]",
        title="CloakPilot Profile",
        border_style="green"
    ))


@app.command(name="list")
def list_profiles() -> None:
    """📋 列出所有配置."""
    profiles_dir = Path("profiles")
    if not profiles_dir.exists():
        console.print("[yellow]⚠️ 暂无配置[/yellow]")
        return

    table = Table(title="👤 浏览器配置列表")
    table.add_column("名称", style="cyan")
    table.add_column("指纹", style="yellow")
    table.add_column("代理", style="blue")
    table.add_column("创建时间", style="dim")

    for profile_file in profiles_dir.glob("*.json"):
        try:
            data = json.loads(profile_file.read_text())
            table.add_row(
                data.get("name", profile_file.stem),
                data.get("fingerprint", "默认")[:20] + "..." if data.get("fingerprint") else "默认",
                data.get("proxy", "无") or "无",
                data.get("created_at", "")[:19],
            )
        except Exception:
            continue

    console.print(table)


@app.command(name="delete")
def delete_profile(
    name: str = typer.Argument(..., help="配置名称"),
    force: bool = typer.Option(False, "--force", "-f", help="强制删除"),
) -> None:
    """🗑️ 删除配置."""
    profile_file = Path("profiles") / f"{name}.json"

    if not profile_file.exists():
        console.print(f"[red]❌ 配置不存在: {name}[/red]")
        raise typer.Exit(1)

    if not force:
        confirm = typer.confirm(f"确定要删除配置 {name} 吗?")
        if not confirm:
            console.print("[yellow]已取消删除[/yellow]")
            raise typer.Exit()

    profile_file.unlink()
    console.print(f"[green]✅ 配置已删除: {name}[/green]")
