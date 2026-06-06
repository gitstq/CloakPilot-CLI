"""🧪 验证器测试."""

import pytest

from cloakpilot_cli.utils.validators import (
    ValidationError,
    validate_fingerprint_id,
    validate_proxy,
    validate_rate_limit,
    validate_timeout,
    validate_url,
    validate_viewport,
)


class TestValidators:
    """测试数据验证器."""

    def test_validate_url_valid(self):
        """测试有效URL."""
        assert validate_url("https://example.com") is True
        assert validate_url("http://localhost:8080") is True
        assert validate_url("https://sub.domain.com/path?query=1") is True

    def test_validate_url_invalid(self):
        """测试无效URL."""
        with pytest.raises(ValidationError):
            validate_url("not-a-url")
        with pytest.raises(ValidationError):
            validate_url("ftp://example.com")
        with pytest.raises(ValidationError):
            validate_url("")

    def test_validate_proxy_valid(self):
        """测试有效代理."""
        assert validate_proxy("http://127.0.0.1:8080") is True
        assert validate_proxy("socks5://user:pass@proxy.com:1080") is True

    def test_validate_proxy_invalid(self):
        """测试无效代理."""
        with pytest.raises(ValidationError):
            validate_proxy("invalid-proxy")
        with pytest.raises(ValidationError):
            validate_proxy("http://localhost")

    def test_validate_fingerprint_id_valid(self):
        """测试有效指纹ID."""
        assert validate_fingerprint_id("fp_20240101_120000_1234") is True

    def test_validate_fingerprint_id_invalid(self):
        """测试无效指纹ID."""
        with pytest.raises(ValidationError):
            validate_fingerprint_id("invalid")
        with pytest.raises(ValidationError):
            validate_fingerprint_id("fp_123")

    def test_validate_viewport_valid(self):
        """测试有效视口."""
        assert validate_viewport(1920, 1080) is True
        assert validate_viewport(3840, 2160) is True

    def test_validate_viewport_invalid(self):
        """测试无效视口."""
        with pytest.raises(ValidationError):
            validate_viewport(100, 1080)
        with pytest.raises(ValidationError):
            validate_viewport(1920, 100)
        with pytest.raises(ValidationError):
            validate_viewport(10000, 1080)

    def test_validate_timeout_valid(self):
        """测试有效超时."""
        assert validate_timeout(30000) is True
        assert validate_timeout(1000) is True

    def test_validate_timeout_invalid(self):
        """测试无效超时."""
        with pytest.raises(ValidationError):
            validate_timeout(500)
        with pytest.raises(ValidationError):
            validate_timeout(400000)

    def test_validate_rate_limit_valid(self):
        """测试有效频率限制."""
        assert validate_rate_limit(60) is True
        assert validate_rate_limit(1) is True

    def test_validate_rate_limit_invalid(self):
        """测试无效频率限制."""
        with pytest.raises(ValidationError):
            validate_rate_limit(0)
        with pytest.raises(ValidationError):
            validate_rate_limit(2000)
