"""🔌 插件管理命令."""

import json
from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

app = typer.Typer(name="plugin", help="🔌 插件管理")
console = Console()


@app.command(name="list")
def list_plugins() -> None:
    """📋 列出所有插件."""
    plugin_dir = Path(".cloakpilot/plugins")
    if not plugin_dir.exists():
        console.print("[yellow]⚠️ 暂无插件[/yellow]")
        return

    table = Table(title="🔌 插件列表")
    table.add_column("名称", style="cyan")
    table.add_column("版本", style="yellow")
    table.add_column("描述", style="blue")
    table.add_column("状态", style="green")

    for plugin_file in plugin_dir.glob("*.json"):
        try:
            data = json.loads(plugin_file.read_text())
            table.add_row(
                data.get("name", plugin_file.stem),
                data.get("version", "unknown"),
                data.get("description", "")[:30],
                "✅ 已启用" if data.get("enabled", True) else "❌ 已禁用",
            )
        except Exception:
            continue

    console.print(table)


@app.command(name="create")
def create_plugin(
    name: str = typer.Argument(..., help="插件名称"),
    description: Optional[str] = typer.Option("", "--description", "-d", help="插件描述"),
) -> None:
    """🆕 创建新插件模板."""
    plugin_dir = Path(".cloakpilot/plugins")
    plugin_dir.mkdir(parents=True, exist_ok=True)

    plugin_data = {
        "name": name,
        "version": "1.0.0",
        "description": description or f"{name} 插件",
        "enabled": True,
        "author": "",
        "entry_point": f"{name}.py",
        "hooks": {
            "before_launch": [],
            "after_launch": [],
            "before_navigate": [],
            "after_navigate": [],
        },
        "config": {},
    }

    plugin_file = plugin_dir / f"{name}.json"
    plugin_file.write_text(json.dumps(plugin_data, indent=2, ensure_ascii=False))

    # 创建插件入口文件模板
    entry_file = plugin_dir / f"{name}.py"
    entry_file.write_text(f'''"""{name} 插件."""

from cloakpilot_cli.plugins.base import BasePlugin


class {name.title()}Plugin(BasePlugin):
    """{name} 插件实现."""

    name = "{name}"
    version = "1.0.0"

    async def before_launch(self, browser_options):
        """浏览器启动前钩子."""
        pass

    async def after_launch(self, browser):
        """浏览器启动后钩子."""
        pass

    async def before_navigate(self, page, url):
        """页面导航前钩子."""
        pass

    async def after_navigate(self, page, url):
        """页面导航后钩子."""
        pass
''')

    console.print(Panel.fit(
        f"[bold green]✅ 插件模板创建成功[/bold green]\n\n"
        f"名称: [cyan]{name}[/cyan]\n"
        f"描述: [yellow]{description or name + ' 插件'}[/yellow]\n"
        f"文件: [blue]{plugin_file}[/blue]\n"
        f"入口: [magenta]{entry_file}[/magenta]",
        title="CloakPilot Plugin",
        border_style="green"
    ))


@app.command(name="enable")
def enable_plugin(
    name: str = typer.Argument(..., help="插件名称"),
) -> None:
    ""️ 启用插件."""
    plugin_file = Path(".cloakpilot/plugins") / f"{name}.json"

    if not plugin_file.exists():
        console.print(f"[red]❌ 插件不存在: {name}[/red]")
        raise typer.Exit(1)

    data = json.loads(plugin_file.read_text())
    data["enabled"] = True
    plugin_file.write_text(json.dumps(data, indent=2, ensure_ascii=False))

    console.print(f"[green]✅ 插件已启用: {name}[/green]")


@app.command(name="disable")
def disable_plugin(
    name: str = typer.Argument(..., help="插件名称"),
) -> None:
    ""️ 禁用插件."""
    plugin_file = Path(".cloakpilot/plugins") / f"{name}.json"

    if not plugin_file.exists():
        console.print(f"[red]❌ 插件不存在: {name}[/red]")
        raise typer.Exit(1)

    data = json.loads(plugin_file.read_text())
    data["enabled"] = False
    plugin_file.write_text(json.dumps(data, indent=2, ensure_ascii=False))

    console.print(f"[yellow]⏸️ 插件已禁用: {name}[/yellow]")
