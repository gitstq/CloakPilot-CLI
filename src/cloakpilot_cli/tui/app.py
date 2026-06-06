"""🖥️ CloakPilot TUI 应用主类."""

from textual.app import App, ComposeResult
from textual.containers import Container, Horizontal, Vertical
from textual.widgets import (
    Button,
    DataTable,
    Footer,
    Header,
    Input,
    Label,
    Log,
    Static,
    TabbedContent,
    TabPane,
)

from cloakpilot_cli import __version__


class CloakPilotApp(App):
    """CloakPilot TUI 应用."""

    CSS = """
    Screen {
        align: center middle;
    }

    #main-container {
        width: 100%;
        height: 100%;
        padding: 1 2;
    }

    #sidebar {
        width: 30;
        height: 100%;
        dock: left;
        background: $surface-darken-1;
        padding: 1;
    }

    #content {
        width: 1fr;
        height: 100%;
        padding: 1;
    }

    .title {
        text-style: bold;
        color: $accent;
        text-align: center;
        margin: 1 0;
    }

    .subtitle {
        color: $text-muted;
        text-align: center;
        margin: 0 0 2 0;
    }

    .status-bar {
        height: 3;
        background: $surface-darken-1;
        color: $text;
        content-align: center middle;
        text-style: bold;
    }

    Button {
        width: 100%;
        margin: 1 0;
    }

    #url-input {
        margin: 1 0;
    }

    #log-output {
        height: 1fr;
        border: solid $primary;
        padding: 1;
    }

    DataTable {
        height: 1fr;
        border: solid $primary;
    }
    """

    BINDINGS = [
        ("q", "quit", "退出"),
        ("r", "refresh", "刷新"),
        ("l", "launch", "启动浏览器"),
    ]

    def compose(self) -> ComposeResult:
        """构建UI界面."""
        yield Header(show_clock=True)

        with Container(id="main-container"):
            with Horizontal():
                # 侧边栏
                with Vertical(id="sidebar"):
                    yield Label("🕵️ CloakPilot", classes="title")
                    yield Label(f"v{__version__}", classes="subtitle")
                    yield Button("🚀 快速访问", id="btn-quick", variant="primary")
                    yield Button("🎭 指纹管理", id="btn-fingerprint")
                    yield Button("🧪 检测测试", id="btn-test")
                    yield Button("⚙️ 设置", id="btn-settings")
                    yield Button("❓ 帮助", id="btn-help")

                # 主内容区
                with Vertical(id="content"):
                    with TabbedContent():
                        with TabPane("🌐 浏览器控制", id="tab-browser"):
                            yield Input(placeholder="输入URL地址...", id="url-input")
                            yield Button("🚀 启动隐形浏览器", id="btn-launch", variant="success")
                            yield Log(id="log-output")

                        with TabPane("🎭 指纹配置", id="tab-fingerprint"):
                            yield DataTable(id="fingerprint-table")

                        with TabPane("🧪 测试结果", id="tab-test"):
                            yield DataTable(id="test-table")

                        with TabPane("📊 状态监控", id="tab-status"):
                            yield Static("系统状态正常\n浏览器: 未启动\n代理: 未配置", id="status-panel")

        yield Footer()

    def on_mount(self) -> None:
        """应用挂载时的初始化."""
        self.title = "🕵️ CloakPilot-CLI"
        self.sub_title = "终端隐形浏览器智能操控引擎"

        # 初始化指纹表格
        fingerprint_table = self.query_one("#fingerprint-table", DataTable)
        fingerprint_table.add_columns("ID", "名称", "平台", "时区", "创建时间")

        # 初始化测试表格
        test_table = self.query_one("#test-table", DataTable)
        test_table.add_columns("测试站点", "状态", "结果")

        # 添加示例数据
        log = self.query_one("#log-output", Log)
        log.write_line("🕵️ CloakPilot TUI 已启动")
        log.write_line("💡 提示: 输入URL并点击启动按钮开始使用")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """处理按钮点击事件."""
        button_id = event.button.id
        log = self.query_one("#log-output", Log)

        if button_id == "btn-launch":
            url_input = self.query_one("#url-input", Input)
            url = url_input.value
            if url:
                log.write_line(f"🚀 正在启动隐形浏览器访问: {url}")
                log.write_line("⏳ 请稍候...")
                # 这里可以调用实际的浏览器启动逻辑
                log.write_line("✅ 浏览器已启动 (模拟)")
            else:
                log.write_line("❌ 请输入有效的URL")

        elif button_id == "btn-quick":
            self.query_one(TabbedContent).active = "tab-browser"
            log.write_line("🚀 切换到快速访问模式")

        elif button_id == "btn-fingerprint":
            self.query_one(TabbedContent).active = "tab-fingerprint"
            log.write_line("🎭 切换到指纹管理")

        elif button_id == "btn-test":
            self.query_one(TabbedContent).active = "tab-test"
            log.write_line("🧪 切换到检测测试")

        elif button_id == "btn-settings":
            log.write_line("⚙️ 设置功能开发中...")

        elif button_id == "btn-help":
            log.write_line("""
🕵️ CloakPilot-CLI 帮助

快捷键:
  q - 退出应用
  r - 刷新数据
  l - 启动浏览器

功能:
  🚀 快速访问 - 输入URL快速启动隐形浏览器
  🎭 指纹管理 - 管理浏览器指纹配置
  🧪 检测测试 - 测试反检测效果
  ⚙️ 设置 - 配置应用参数

提示:
  输入URL时请包含协议头 (http:// 或 https://)
            """)

    def action_refresh(self) -> None:
        """刷新数据."""
        log = self.query_one("#log-output", Log)
        log.write_line("🔄 数据已刷新")

    def action_launch(self) -> None:
        """启动浏览器快捷键."""
        self.query_one(TabbedContent).active = "tab-browser"
        log = self.query_one("#log-output", Log)
        log.write_line("🚀 请使用按钮或输入URL启动浏览器")
