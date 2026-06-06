"""💾 会话管理命令."""

import json
from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

app = typer.Typer(name="session", help="💾 会话管理")
console = Console()


@app.command(name="list")
def list_sessions() -> None:
    """📋 列出所有会话."""
    sessions_dir = Path("sessions")
    if not sessions_dir.exists():
        console.print("[yellow]⚠️ 暂无会话[/yellow]")
        return

    table = Table(title="💾 会话列表")
    table.add_column("ID", style="cyan")
    table.add_column("URL", style="blue")
    table.add_column("创建时间", style="dim")
    table.add_column("状态", style="yellow")

    for session_file in sessions_dir.glob("*.json"):
        try:
            data = json.loads(session_file.read_text())
            table.add_row(
                session_file.stem,
                data.get("url", "")[:50],
                data.get("created_at", "")[:19],
                data.get("status", "unknown"),
            )
        except Exception:
            continue

    console.print(table)


@app.command(name="delete")
def delete_session(
    session_id: str = typer.Argument(..., help="会话ID"),
) -> None:
    """🗑️ 删除会话."""
    session_file = Path("sessions") / f"{session_id}.json"

    if not session_file.exists():
        console.print(f"[red]❌ 会话不存在: {session_id}[/red]")
        raise typer.Exit(1)

    session_file.unlink()
    console.print(f"[green]✅ 会话已删除: {session_id}[/green]")


@app.command(name="clear")
def clear_sessions(
    force: bool = typer.Option(False, "--force", "-f", help="强制清空"),
) -> None:
    ""️ 清空所有会话."""
    sessions_dir = Path("sessions")
    if not sessions_dir.exists():
        console.print("[yellow]⚠️ 会话目录不存在[/yellow]")
        return

    session_files = list(sessions_dir.glob("*.json"))
    if not session_files:
        console.print("[yellow]⚠️ 暂无会话[/yellow]")
        return

    if not force:
        confirm = typer.confirm(f"确定要删除全部 {len(session_files)} 个会话吗?")
        if not confirm:
            console.print("[yellow]已取消[/yellow]")
            raise typer.Exit()

    for session_file in session_files:
        session_file.unlink()

    console.print(f"[green]✅ 已清空 {len(session_files)} 个会话[/green]")
