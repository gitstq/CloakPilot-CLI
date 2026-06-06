"""⚙️ CloakPilot 配置管理."""

from pathlib import Path
from typing import Optional

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """CloakPilot 全局配置."""

    model_config = SettingsConfigDict(
        env_prefix="CLOAKPILOT_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # 基础配置
    app_name: str = "CloakPilot-CLI"
    version: str = "1.0.0"
    verbose: bool = Field(default=False, description="详细日志模式")

    # 浏览器配置
    default_headless: bool = Field(default=True, description="默认无头模式")
    default_timeout: int = Field(default=30000, description="默认超时(ms)")
    default_viewport_width: int = Field(default=1920, description="默认视口宽度")
    default_viewport_height: int = Field(default=1080, description="默认视口高度")

    # 隐形配置
    stealth_level: str = Field(default="high", description="隐形级别: low/medium/high/max")
    enable_webgl_mask: bool = Field(default=True, description="启用WebGL指纹掩码")
    enable_canvas_mask: bool = Field(default=True, description="启用Canvas指纹掩码")
    enable_font_mask: bool = Field(default=True, description="启用字体指纹掩码")
    enable_timezone_mask: bool = Field(default=True, description="启用时区掩码")
    enable_language_mask: bool = Field(default=True, description="启用语言掩码")

    # 合规配置
    compliance_mode: bool = Field(default=True, description="合规模式")
    max_requests_per_minute: int = Field(default=60, description="每分钟最大请求数")
    respect_robots_txt: bool = Field(default=True, description="遵守robots.txt")
    user_agent_rotation: bool = Field(default=True, description="User-Agent轮换")

    # 路径配置
    data_dir: Path = Field(default=Path(".cloakpilot"), description="数据目录")
    session_dir: Path = Field(default=Path("sessions"), description="会话目录")
    profile_dir: Path = Field(default=Path("profiles"), description="配置目录")
    screenshot_dir: Path = Field(default=Path("screenshots"), description="截图目录")
    log_dir: Path = Field(default=Path("logs"), description="日志目录")
    plugin_dir: Path = Field(default=Path(".cloakpilot/plugins"), description="插件目录")

    # MCP配置
    mcp_enabled: bool = Field(default=True, description="启用MCP服务")
    mcp_port: int = Field(default=8765, description="MCP服务端口")
    mcp_host: str = Field(default="127.0.0.1", description="MCP服务主机")

    @property
    def stealth_js_path(self) -> Path:
        """获取stealth JS脚本路径."""
        return self.data_dir / "stealth.js"

    def ensure_dirs(self) -> None:
        """确保所有目录存在."""
        for path in [self.data_dir, self.session_dir, self.profile_dir,
                     self.screenshot_dir, self.log_dir, self.plugin_dir]:
            path.mkdir(parents=True, exist_ok=True)


settings = Settings()
