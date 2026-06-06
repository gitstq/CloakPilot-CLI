"""👆 浏览器指纹生成与管理模块."""

import json
import random
from dataclasses import asdict, dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from fake_useragent import UserAgent
from loguru import logger


@dataclass
class WebGLFingerprint:
    """WebGL指纹数据."""
    vendor: str = "Intel Inc."
    renderer: str = "Intel Iris Xe Graphics"
    unmasked_vendor: str = "Intel Inc."
    unmasked_renderer: str = "Intel Iris Xe Graphics"
    aliased_line_width_range: List[int] = field(default_factory=lambda: [1, 1])
    aliased_point_size_range: List[int] = field(default_factory=lambda: [1, 255])
    alpha_bits: int = 8
    blue_bits: int = 8
    depth_bits: int = 24
    green_bits: int = 8
    red_bits: int = 8
    max_combined_texture_image_units: int = 32
    max_cube_map_texture_size: int = 16384
    max_fragment_uniform_vectors: int = 1024
    max_renderbuffer_size: int = 16384
    max_texture_image_units: int = 16
    max_texture_size: int = 16384
    max_varying_vectors: int = 30
    max_vertex_attribs: int = 16
    max_vertex_texture_image_units: int = 16
    max_vertex_uniform_vectors: int = 4096
    precision_formats: Dict[str, Any] = field(default_factory=dict)
    extensions: List[str] = field(default_factory=lambda: [
        "WEBGL_debug_renderer_info",
        "EXT_texture_filter_anisotropic",
        "EXT_disjoint_timer_query",
        "WEBGL_compressed_texture_s3tc",
    ])


@dataclass
class CanvasFingerprint:
    """Canvas指纹数据."""
    noise_level: float = 0.5
    channel_variation: int = 2


@dataclass
class FontFingerprint:
    """字体指纹数据."""
    standard_fonts: List[str] = field(default_factory=lambda: [
        "Arial", "Times New Roman", "Helvetica", "Verdana",
        "Georgia", "Courier New", "Trebuchet MS", "Impact",
    ])
    installed_fonts: List[str] = field(default_factory=lambda: [
        "Arial", "Arial Black", "Arial Narrow", "Comic Sans MS",
        "Courier New", "Georgia", "Impact", "Times New Roman",
        "Trebuchet MS", "Verdana", "Helvetica", "Palatino",
    ])


@dataclass
class ScreenFingerprint:
    """屏幕指纹数据."""
    width: int = 1920
    height: int = 1080
    avail_width: int = 1920
    avail_height: int = 1040
    color_depth: int = 24
    pixel_depth: int = 24
    device_pixel_ratio: float = 1.0


@dataclass
class NavigatorFingerprint:
    """Navigator对象指纹数据."""
    user_agent: str = ""
    app_version: str = ""
    platform: str = "Win32"
    language: str = "zh-CN"
    languages: List[str] = field(default_factory=lambda: ["zh-CN", "zh", "en"])
    on_line: bool = True
    cookie_enabled: bool = True
    hardware_concurrency: int = 8
    device_memory: int = 8
    max_touch_points: int = 0
    pdf_viewer_enabled: bool = True
    webdriver: bool = False


@dataclass
class TimezoneFingerprint:
    """时区指纹数据."""
    timezone: str = "Asia/Shanghai"
    timezone_offset: int = -480
    locale: str = "zh-CN"


@dataclass
class BrowserFingerprint:
    """完整浏览器指纹."""
    id: str = ""
    name: str = ""
    created_at: str = ""
    navigator: NavigatorFingerprint = field(default_factory=NavigatorFingerprint)
    screen: ScreenFingerprint = field(default_factory=ScreenFingerprint)
    webgl: WebGLFingerprint = field(default_factory=WebGLFingerprint)
    canvas: CanvasFingerprint = field(default_factory=CanvasFingerprint)
    font: FontFingerprint = field(default_factory=FontFingerprint)
    timezone: TimezoneFingerprint = field(default_factory=TimezoneFingerprint)
    plugins: List[Dict[str, Any]] = field(default_factory=list)
    vendor: str = "Google Inc."
    product: str = "Gecko"
    product_sub: str = "20030107"


class FingerprintManager:
    """指纹管理器 - 负责生成、存储、加载浏览器指纹."""

    # 预定义的User-Agent池
    USER_AGENTS = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36 Edg/125.0.0.0",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:127.0) Gecko/20100101 Firefox/127.0",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Safari/605.1.15",
    ]

    # 预定义的WebGL配置
    WEBGL_CONFIGS = [
        {"vendor": "Intel Inc.", "renderer": "Intel Iris Xe Graphics"},
        {"vendor": "NVIDIA Corporation", "renderer": "NVIDIA GeForce RTX 3060/PCIe/SSE2"},
        {"vendor": "AMD", "renderer": "AMD Radeon RX 6700 XT"},
        {"vendor": "Apple Inc.", "renderer": "Apple M3 Pro"},
    ]

    # 预定义的时区配置
    TIMEZONE_CONFIGS = [
        {"timezone": "Asia/Shanghai", "timezone_offset": -480, "locale": "zh-CN"},
        {"timezone": "Asia/Tokyo", "timezone_offset": -540, "locale": "ja-JP"},
        {"timezone": "America/New_York", "timezone_offset": 300, "locale": "en-US"},
        {"timezone": "Europe/London", "timezone_offset": 0, "locale": "en-GB"},
        {"timezone": "Asia/Singapore", "timezone_offset": -480, "locale": "en-SG"},
    ]

    def __init__(self, profiles_dir: Optional[Path] = None) -> None:
        self.profiles_dir = profiles_dir or Path("profiles")
        self.profiles_dir.mkdir(parents=True, exist_ok=True)
        self._ua = UserAgent(fallback=self.USER_AGENTS[0])

    def generate_fingerprint(
        self,
        name: Optional[str] = None,
        platform: Optional[str] = None,
    ) -> BrowserFingerprint:
        """生成新的浏览器指纹.

        Args:
            name: 指纹名称
            platform: 指定平台 (win/mac/linux)

        Returns:
            BrowserFingerprint: 生成的指纹对象
        """
        fp_id = f"fp_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{random.randint(1000, 9999)}"

        # 选择平台
        if platform is None:
            platform = random.choice(["win", "mac", "linux"])

        # 生成User-Agent
        user_agent = self._generate_user_agent(platform)

        # 选择WebGL配置
        webgl_config = random.choice(self.WEBGL_CONFIGS)

        # 选择时区配置
        tz_config = random.choice(self.TIMEZONE_CONFIGS)

        # 生成屏幕配置
        screen_config = self._generate_screen_config(platform)

        fingerprint = BrowserFingerprint(
            id=fp_id,
            name=name or f"Profile {fp_id[-4:]}",
            created_at=datetime.now().isoformat(),
            navigator=NavigatorFingerprint(
                user_agent=user_agent,
                app_version=user_agent.split("Mozilla/")[-1],
                platform="Win32" if platform == "win" else "MacIntel" if platform == "mac" else "Linux x86_64",
                language=tz_config["locale"].split("-")[0],
                languages=[tz_config["locale"], "en"],
                hardware_concurrency=random.choice([4, 6, 8, 12, 16]),
                device_memory=random.choice([4, 8, 16, 32]),
            ),
            screen=screen_config,
            webgl=WebGLFingerprint(
                vendor=webgl_config["vendor"],
                renderer=webgl_config["renderer"],
                unmasked_vendor=webgl_config["vendor"],
                unmasked_renderer=webgl_config["renderer"],
            ),
            canvas=CanvasFingerprint(
                noise_level=random.uniform(0.3, 0.7),
                channel_variation=random.randint(1, 3),
            ),
            timezone=TimezoneFingerprint(
                timezone=tz_config["timezone"],
                timezone_offset=tz_config["timezone_offset"],
                locale=tz_config["locale"],
            ),
        )

        logger.info(f"Generated fingerprint: {fp_id} ({platform})")
        return fingerprint

    def _generate_user_agent(self, platform: str) -> str:
        """生成指定平台的User-Agent."""
        if platform == "win":
            return (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                f"Chrome/{random.randint(120, 126)}.0.0.0 Safari/537.36"
            )
        elif platform == "mac":
            return (
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                f"Chrome/{random.randint(120, 126)}.0.0.0 Safari/537.36"
            )
        else:
            return (
                "Mozilla/5.0 (X11; Linux x86_64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                f"Chrome/{random.randint(120, 126)}.0.0.0 Safari/537.36"
            )

    def _generate_screen_config(self, platform: str) -> ScreenFingerprint:
        """生成屏幕配置."""
        resolutions = [
            (1920, 1080), (2560, 1440), (3840, 2160),
            (1366, 768), (1440, 900), (1680, 1050),
        ]
        width, height = random.choice(resolutions)
        return ScreenFingerprint(
            width=width,
            height=height,
            avail_width=width,
            avail_height=height - 40,  # 任务栏高度
            device_pixel_ratio=2.0 if platform == "mac" else 1.0,
        )

    def save_fingerprint(self, fingerprint: BrowserFingerprint) -> Path:
        """保存指纹到文件.

        Args:
            fingerprint: 指纹对象

        Returns:
            Path: 保存的文件路径
        """
        file_path = self.profiles_dir / f"{fingerprint.id}.json"
        data = asdict(fingerprint)
        file_path.write_text(json.dumps(data, indent=2, ensure_ascii=False))
        logger.info(f"Saved fingerprint to: {file_path}")
        return file_path

    def load_fingerprint(self, fp_id: str) -> Optional[BrowserFingerprint]:
        """从文件加载指纹.

        Args:
            fp_id: 指纹ID

        Returns:
            Optional[BrowserFingerprint]: 指纹对象或None
        """
        file_path = self.profiles_dir / f"{fp_id}.json"
        if not file_path.exists():
            logger.warning(f"Fingerprint not found: {fp_id}")
            return None

        data = json.loads(file_path.read_text())
        return self._dict_to_fingerprint(data)

    def list_fingerprints(self) -> List[BrowserFingerprint]:
        """列出所有已保存的指纹.

        Returns:
            List[BrowserFingerprint]: 指纹列表
        """
        fingerprints = []
        for file_path in self.profiles_dir.glob("fp_*.json"):
            try:
                data = json.loads(file_path.read_text())
                fingerprints.append(self._dict_to_fingerprint(data))
            except Exception as e:
                logger.warning(f"Failed to load fingerprint {file_path}: {e}")
        return fingerprints

    def delete_fingerprint(self, fp_id: str) -> bool:
        """删除指纹.

        Args:
            fp_id: 指纹ID

        Returns:
            bool: 是否成功删除
        """
        file_path = self.profiles_dir / f"{fp_id}.json"
        if file_path.exists():
            file_path.unlink()
            logger.info(f"Deleted fingerprint: {fp_id}")
            return True
        return False

    def _dict_to_fingerprint(self, data: Dict[str, Any]) -> BrowserFingerprint:
        """将字典转换为指纹对象."""
        return BrowserFingerprint(
            id=data.get("id", ""),
            name=data.get("name", ""),
            created_at=data.get("created_at", ""),
            navigator=NavigatorFingerprint(**data.get("navigator", {})),
            screen=ScreenFingerprint(**data.get("screen", {})),
            webgl=WebGLFingerprint(**data.get("webgl", {})),
            canvas=CanvasFingerprint(**data.get("canvas", {})),
            font=FontFingerprint(**data.get("font", {})),
            timezone=TimezoneFingerprint(**data.get("timezone", {})),
            plugins=data.get("plugins", []),
            vendor=data.get("vendor", "Google Inc."),
            product=data.get("product", "Gecko"),
            product_sub=data.get("product_sub", "20030107"),
        )
