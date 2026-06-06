"""🔌 插件基类定义."""

from abc import ABC, abstractmethod
from typing import Any, Dict


class BasePlugin(ABC):
    """CloakPilot 插件基类.

    所有插件必须继承此类并实现相应的方法。
    """

    name: str = ""
    version: str = "1.0.0"
    description: str = ""
    author: str = ""

    def __init__(self, config: Dict[str, Any] = None) -> None:
        self.config = config or {}

    async def before_launch(self, browser_options: Dict[str, Any]) -> Dict[str, Any]:
        """浏览器启动前钩子.

        Args:
            browser_options: 浏览器启动选项

        Returns:
            修改后的浏览器启动选项
        """
        return browser_options

    async def after_launch(self, browser: Any) -> None:
        """浏览器启动后钩子.

        Args:
            browser: 浏览器实例
        """
        pass

    async def before_navigate(self, page: Any, url: str) -> None:
        """页面导航前钩子.

        Args:
            page: 页面实例
            url: 目标URL
        """
        pass

    async def after_navigate(self, page: Any, url: str) -> None:
        """页面导航后钩子.

        Args:
            page: 页面实例
            url: 目标URL
        """
        pass

    async def before_close(self, browser: Any) -> None:
        """浏览器关闭前钩子.

        Args:
            browser: 浏览器实例
        """
        pass

    def get_config(self, key: str, default: Any = None) -> Any:
        """获取插件配置项.

        Args:
            key: 配置键
            default: 默认值

        Returns:
            配置值
        """
        return self.config.get(key, default)
