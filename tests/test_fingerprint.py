"""🧪 指纹模块测试."""

import pytest
from pathlib import Path

from cloakpilot_cli.core.fingerprint import (
    BrowserFingerprint,
    CanvasFingerprint,
    FingerprintManager,
    FontFingerprint,
    NavigatorFingerprint,
    ScreenFingerprint,
    TimezoneFingerprint,
    WebGLFingerprint,
)


class TestFingerprintManager:
    """测试指纹管理器."""

    def test_generate_fingerprint(self):
        """测试生成指纹."""
        manager = FingerprintManager(profiles_dir=Path("test_profiles"))
        fp = manager.generate_fingerprint()

        assert fp.id.startswith("fp_")
        assert fp.navigator.user_agent != ""
        assert fp.screen.width > 0
        assert fp.screen.height > 0
        assert fp.webgl.vendor != ""
        assert fp.timezone.timezone != ""

    def test_generate_fingerprint_with_platform(self):
        """测试指定平台生成指纹."""
        manager = FingerprintManager(profiles_dir=Path("test_profiles"))

        fp_win = manager.generate_fingerprint(platform="win")
        assert "Win32" in fp_win.navigator.platform

        fp_mac = manager.generate_fingerprint(platform="mac")
        assert "MacIntel" in fp_mac.navigator.platform

        fp_linux = manager.generate_fingerprint(platform="linux")
        assert "Linux" in fp_linux.navigator.platform

    def test_save_and_load_fingerprint(self):
        """测试保存和加载指纹."""
        manager = FingerprintManager(profiles_dir=Path("test_profiles"))
        fp = manager.generate_fingerprint(name="test_fp")

        # 保存
        path = manager.save_fingerprint(fp)
        assert path.exists()

        # 加载
        loaded = manager.load_fingerprint(fp.id)
        assert loaded is not None
        assert loaded.id == fp.id
        assert loaded.name == fp.name

        # 清理
        path.unlink()

    def test_list_fingerprints(self):
        """测试列出指纹."""
        manager = FingerprintManager(profiles_dir=Path("test_profiles"))
        fp1 = manager.generate_fingerprint()
        fp2 = manager.generate_fingerprint()

        manager.save_fingerprint(fp1)
        manager.save_fingerprint(fp2)

        fingerprints = manager.list_fingerprints()
        assert len(fingerprints) >= 2

        # 清理
        manager.delete_fingerprint(fp1.id)
        manager.delete_fingerprint(fp2.id)

    def test_delete_fingerprint(self):
        """测试删除指纹."""
        manager = FingerprintManager(profiles_dir=Path("test_profiles"))
        fp = manager.generate_fingerprint()
        manager.save_fingerprint(fp)

        assert manager.delete_fingerprint(fp.id) is True
        assert manager.load_fingerprint(fp.id) is None
        assert manager.delete_fingerprint(fp.id) is False


class TestFingerprintData:
    """测试指纹数据结构."""

    def test_navigator_fingerprint(self):
        """测试Navigator指纹."""
        nav = NavigatorFingerprint(
            user_agent="Mozilla/5.0",
            platform="Win32",
            hardware_concurrency=8,
        )
        assert nav.user_agent == "Mozilla/5.0"
        assert nav.platform == "Win32"
        assert nav.hardware_concurrency == 8

    def test_screen_fingerprint(self):
        """测试屏幕指纹."""
        screen = ScreenFingerprint(width=1920, height=1080)
        assert screen.width == 1920
        assert screen.height == 1080

    def test_webgl_fingerprint(self):
        """测试WebGL指纹."""
        webgl = WebGLFingerprint(vendor="Intel Inc.", renderer="Intel Iris Xe")
        assert webgl.vendor == "Intel Inc."
        assert webgl.renderer == "Intel Iris Xe"

    def test_browser_fingerprint(self):
        """测试完整浏览器指纹."""
        fp = BrowserFingerprint(
            id="fp_test",
            name="Test",
            navigator=NavigatorFingerprint(user_agent="Test UA"),
        )
        assert fp.id == "fp_test"
        assert fp.name == "Test"
        assert fp.navigator.user_agent == "Test UA"
