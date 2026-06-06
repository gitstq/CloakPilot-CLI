"""🥷 隐形浏览器核心引擎."""

import asyncio
from pathlib import Path
from typing import Any, Dict, List, Optional

from loguru import logger
from playwright.async_api import Browser, BrowserContext, Page, Playwright, async_playwright

from cloakpilot_cli.core.config import settings
from cloakpilot_cli.core.fingerprint import BrowserFingerprint


class StealthBrowser:
    """隐形浏览器 - 基于Playwright的防检测浏览器封装."""

    def __init__(
        self,
        fingerprint: Optional[BrowserFingerprint] = None,
        headless: bool = True,
        proxy: Optional[str] = None,
        viewport: Optional[Dict[str, int]] = None,
        user_data_dir: Optional[str] = None,
        extra_args: Optional[List[str]] = None,
    ) -> None:
        self.fingerprint = fingerprint
        self.headless = headless
        self.proxy = proxy
        self.viewport = viewport or {
            "width": settings.default_viewport_width,
            "height": settings.default_viewport_height,
        }
        self.user_data_dir = user_data_dir
        self.extra_args = extra_args or []

        self._playwright: Optional[Playwright] = None
        self._browser: Optional[Browser] = None
        self._context: Optional[BrowserContext] = None
        self._page: Optional[Page] = None

    async def launch(self) -> Browser:
        """启动隐形浏览器.

        Returns:
            Browser: 浏览器实例
        """
        self._playwright = await async_playwright().start()

        # 构建启动参数
        args = [
            "--disable-blink-features=AutomationControlled",
            "--disable-features=IsolateOrigins,site-per-process",
            "--disable-site-isolation-trials",
            "--disable-web-security",
            "--disable-features=BlockInsecurePrivateNetworkRequests",
            "--disable-dev-shm-usage",
            "--no-sandbox",
            "--disable-setuid-sandbox",
            "--disable-accelerated-2d-canvas",
            "--disable-gpu",
            "--window-size=1920,1080",
            "--start-maximized",
            "--hide-scrollbars",
            "--disable-notifications",
            "--disable-extensions",
            "--disable-infobars",
            "--ignore-certificate-errors",
            "--ignore-ssl-errors",
            "--disable-popup-blocking",
            "--disable-translate",
            "--disable-logging",
            "--disable-default-apps",
            "--no-first-run",
            "--no-default-browser-check",
            "--disable-background-timer-throttling",
            "--disable-backgrounding-occluded-windows",
            "--disable-renderer-backgrounding",
            "--disable-features=TranslateUI",
            "--disable-component-extensions-with-background-pages",
            "--disable-ipc-flooding-protection",
            "--force-color-profile=srgb",
            "--metrics-recording-only",
            "--disable-background-networking",
            "--enable-features=NetworkService,NetworkServiceInProcess",
            "--disable-hang-monitor",
            "--disable-prompt-on-repost",
            "--force-webrtc-ip-handling-policy=default_public_and_private_interfaces",
            "--disable-features=EnableInterestGroupAPI,PrivacySandboxAdsAPIsOverride",
            "--disable-features=FencedFrames",
            "--disable-features=SharedStorageAPI",
            "--disable-features=AttributionReportingCrossAppWeb",
        ]

        # 添加额外参数
        args.extend(self.extra_args)

        # 构建浏览器上下文选项
        context_options: Dict[str, Any] = {
            "viewport": self.viewport,
            "screen": self.viewport,
            "locale": "zh-CN",
            "timezone_id": "Asia/Shanghai",
            "geolocation": {"latitude": 31.2304, "longitude": 121.4737},
            "permissions": ["geolocation"],
            "color_scheme": "light",
            "reduced_motion": "no_preference",
            "forced_colors": "none",
        }

        # 应用指纹配置
        if self.fingerprint:
            context_options.update({
                "user_agent": self.fingerprint.navigator.user_agent,
                "locale": self.fingerprint.timezone.locale,
                "timezone_id": self.fingerprint.timezone.timezone,
                "viewport": {
                    "width": self.fingerprint.screen.width,
                    "height": self.fingerprint.screen.height,
                },
                "screen": {
                    "width": self.fingerprint.screen.width,
                    "height": self.fingerprint.screen.height,
                },
                "device_scale_factor": self.fingerprint.screen.device_pixel_ratio,
            })

        # 代理配置
        if self.proxy:
            context_options["proxy"] = {"server": self.proxy}

        # 启动浏览器
        browser_type = self._playwright.chromium
        browser_options = {
            "headless": self.headless,
            "args": args,
        }

        if self.user_data_dir:
            browser_options["user_data_dir"] = self.user_data_dir

        self._browser = await browser_type.launch(**browser_options)
        self._context = await self._browser.new_context(**context_options)

        # 注入隐形脚本
        await self._inject_stealth_scripts()

        logger.info("🥷 Stealth browser launched successfully")
        return self._browser

    async def _inject_stealth_scripts(self) -> None:
        """注入隐形脚本 - 覆盖浏览器指纹特征."""
        if not self._context:
            return

        scripts = []

        # 1. 覆盖 navigator.webdriver
        scripts.append("""
            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined,
                configurable: true
            });
        """)

        # 2. 覆盖 chrome 对象
        scripts.append("""
            window.chrome = {
                runtime: {},
                loadTimes: function() {},
                csi: function() {},
                app: {}
            };
        """)

        # 3. 覆盖 permissions.query
        scripts.append("""
            const originalQuery = window.navigator.permissions.query;
            window.navigator.permissions.query = (parameters) => (
                parameters.name === 'notifications' ||
                parameters.name === 'midi' ||
                parameters.name === 'midi-sysex'
                    ? Promise.resolve({ state: Notification.permission })
                    : originalQuery(parameters)
            );
        """)

        # 4. 覆盖 plugins
        scripts.append("""
            Object.defineProperty(navigator, 'plugins', {
                get: function() {
                    return [
                        {
                            0: {type: "application/x-google-chrome-pdf", suffixes: "pdf", description: "Portable Document Format"},
                            description: "Portable Document Format",
                            filename: "internal-pdf-viewer",
                            length: 1,
                            name: "Chrome PDF Plugin"
                        },
                        {
                            0: {type: "application/pdf", suffixes: "pdf", description: ""},
                            description: "",
                            filename: "mhjfbmdgcfjbbpaeojofohoefgiehjai",
                            length: 1,
                            name: "Chrome PDF Viewer"
                        }
                    ];
                }
            });
        """)

        # 5. 覆盖 Canvas fingerprint
        scripts.append("""
            const originalToDataURL = HTMLCanvasElement.prototype.toDataURL;
            const originalGetImageData = CanvasRenderingContext2D.prototype.getImageData;
            const noise = {};

            HTMLCanvasElement.prototype.toDataURL = function(type) {
                if (this.width > 16 && this.height > 16) {
                    const ctx = this.getContext('2d');
                    if (ctx) {
                        const imageData = ctx.getImageData(0, 0, this.width, this.height);
                        for (let i = 0; i < imageData.data.length; i += 4) {
                            imageData.data[i] += (Math.random() - 0.5) * 2;
                            imageData.data[i + 1] += (Math.random() - 0.5) * 2;
                            imageData.data[i + 2] += (Math.random() - 0.5) * 2;
                        }
                        ctx.putImageData(imageData, 0, 0);
                    }
                }
                return originalToDataURL.apply(this, arguments);
            };
        """)

        # 6. 覆盖 WebGL fingerprint
        if self.fingerprint:
            webgl_vendor = self.fingerprint.webgl.vendor
            webgl_renderer = self.fingerprint.webgl.renderer
            scripts.append(f"""
                const getParameter = WebGLRenderingContext.prototype.getParameter;
                WebGLRenderingContext.prototype.getParameter = function(parameter) {{
                    if (parameter === 37445) {{
                        return '{webgl_vendor}';
                    }}
                    if (parameter === 37446) {{
                        return '{webgl_renderer}';
                    }}
                    return getParameter(parameter);
                }};
            """)

        # 7. 覆盖 Notification.permission
        scripts.append("""
            Object.defineProperty(Notification, 'permission', {
                get: function() { return 'default'; }
            });
        """)

        # 8. 覆盖 navigator.languages
        if self.fingerprint:
            languages = self.fingerprint.navigator.languages
            scripts.append(f"""
                Object.defineProperty(navigator, 'languages', {{
                    get: function() {{ return {languages}; }}
                }});
            """)

        # 9. 覆盖 outerWidth/outerHeight
        scripts.append("""
            Object.defineProperty(window, 'outerWidth', {
                get: function() { return window.innerWidth; }
            });
            Object.defineProperty(window, 'outerHeight', {
                get: function() { return window.innerHeight + 40; }
            });
        """)

        # 10. 覆盖 deviceMemory
        if self.fingerprint:
            device_memory = self.fingerprint.navigator.device_memory
            scripts.append(f"""
                Object.defineProperty(navigator, 'deviceMemory', {{
                    get: function() {{ return {device_memory}; }}
                }});
            """)

        # 11. 覆盖 hardwareConcurrency
        if self.fingerprint:
            hardware_concurrency = self.fingerprint.navigator.hardware_concurrency
            scripts.append(f"""
                Object.defineProperty(navigator, 'hardwareConcurrency', {{
                    get: function() {{ return {hardware_concurrency}; }}
                }});
            """)

        # 12. 删除 __proto__.constructor 中的 webdriver 痕迹
        scripts.append("""
            delete navigator.__proto__.webdriver;
        """)

        # 注入所有脚本
        for script in scripts:
            await self._context.add_init_script(script)

        logger.info(f"✅ Injected {len(scripts)} stealth scripts")

    async def new_page(self) -> Page:
        """创建新页面.

        Returns:
            Page: 页面实例
        """
        if not self._context:
            raise RuntimeError("Browser not launched. Call launch() first.")

        self._page = await self._context.new_page()
        return self._page

    async def close(self) -> None:
        """关闭浏览器."""
        if self._context:
            await self._context.close()
            self._context = None

        if self._browser:
            await self._browser.close()
            self._browser = None

        if self._playwright:
            await self._playwright.stop()
            self._playwright = None

        logger.info("🛑 Browser closed")

    async def __aenter__(self) -> "StealthBrowser":
        await self.launch()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb) -> None:
        await self.close()

    @property
    def page(self) -> Optional[Page]:
        """获取当前页面."""
        return self._page

    @property
    def context(self) -> Optional[BrowserContext]:
        """获取当前上下文."""
        return self._context

    @property
    def browser(self) -> Optional[Browser]:
        """获取浏览器实例."""
        return self._browser
