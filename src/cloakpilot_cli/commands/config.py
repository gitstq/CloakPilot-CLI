"""⚙️ 配置管理命令."""

from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.panel import Panel

app = typer.Typer(name="config", help="⚙️ 配置管理")
console = Console()

DEFAULT_CONFIG = """# CloakPilot 配置文件
# 此文件控制 CloakPilot-CLI 的全局行为

# 浏览器默认设置
default_headless: true
default_timeout: 30000
default_viewport_width: 1920
default_viewport_height: 1080

# 隐形级别: low / medium / high / max
stealth_level: high

# 指纹掩码开关
enable_webgl_mask: true
enable_canvas_mask: true
enable_font_mask: true
enable_timezone_mask: true
enable_language_mask: true

# 合规模式
compliance_mode: true
max_requests_per_minute: 60
respect_robots_txt: true
user_agent_rotation: true

# MCP 服务设置
mcp_enabled: true
mcp_port: 8765
mcp_host: 127.0.0.1

# 代理设置 (可选)
# default_proxy: http://127.0.0.1:7890
"""


@app.command(name="init")
def init_config() -> None:
    """🆕 初始化配置文件."""
    config_dir = Path(".cloakpilot")
    config_dir.mkdir(exist_ok=True)

    config_file = config_dir / "config.yaml"
    if config_file.exists():
        overwrite = typer.confirm("配置文件已存在，是否覆盖?")
        if not overwrite:
            console.print("[yellow]已取消[/yellow]")
            raise typer.Exit()

    config_file.write_text(DEFAULT_CONFIG)

    console.print(Panel.fit(
        f"[bold green]✅ 配置文件已初始化[/bold green]\n\n"
        f"路径: [cyan]{config_file.absolute()}[/cyan]\n\n"
        f"[dim]使用 `cloakpilot config show` 查看当前配置[/dim]",
        title="CloakPilot Config",
        border_style="green"
    ))


@app.command(name="show")
def show_config() -> None:
    ""️ 显示当前配置."""
    config_file = Path(".cloakpilot/config.yaml")

    if not config_file.exists():
        console.print("[yellow]⚠️ 配置文件不存在，请先运行 `cloakpilot config init`[/yellow]")
        raise typer.Exit(1)

    content = config_file.read_text()
    console.print(Panel.fit(
        content,
        title="⚙️ 当前配置",
        border_style="cyan"
    ))


@app.command(name="edit")
def edit_config() -> None:
    ""️ 编辑配置文件."""
    config_file = Path(".cloakpilot/config.yaml")

    if not config_file.exists():
        console.print("[yellow]⚠️ 配置文件不存在，请先运行 `cloakpilot config init`[/yellow]")
        raise typer.Exit(1)

    # 尝试使用系统默认编辑器
    import os
    import subprocess

    editor = os.environ.get("EDITOR", "nano")
    try:
        subprocess.call([editor, str(config_file)])
        console.print("[green]✅ 配置已更新[/green]")
    except FileNotFoundError:
        console.print(f"[red]❌ 无法找到编辑器: {editor}[/red]")
        console.print(f"[yellow]请手动编辑: {config_file.absolute()}[/yellow]")
