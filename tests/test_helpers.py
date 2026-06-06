"""🧪 工具函数测试."""

from cloakpilot_cli.utils.helpers import (
    format_bytes,
    generate_id,
    hash_string,
    is_valid_url,
    mask_sensitive_data,
    sanitize_filename,
    truncate_string,
)


class TestHelpers:
    """测试通用工具函数."""

    def test_generate_id(self):
        """测试ID生成."""
        id1 = generate_id("test")
        id2 = generate_id("test")
        assert id1.startswith("test_")
        assert id1 != id2

    def test_hash_string(self):
        """测试字符串哈希."""
        hash1 = hash_string("test", "md5")
        assert len(hash1) == 32

        hash2 = hash_string("test", "sha256")
        assert len(hash2) == 64

    def test_format_bytes(self):
        """测试字节格式化."""
        assert "B" in format_bytes(100)
        assert "KB" in format_bytes(1024)
        assert "MB" in format_bytes(1024 * 1024)

    def test_truncate_string(self):
        """测试字符串截断."""
        long_text = "a" * 200
        truncated = truncate_string(long_text, 50)
        assert len(truncated) <= 53
        assert "..." in truncated

    def test_is_valid_url(self):
        """测试URL验证."""
        assert is_valid_url("https://example.com") is True
        assert is_valid_url("http://localhost") is True
        assert is_valid_url("not-a-url") is False

    def test_sanitize_filename(self):
        """测试文件名清理."""
        assert sanitize_filename("test<file>.txt") == "test_file_.txt"
        assert sanitize_filename("normal.txt") == "normal.txt"

    def test_mask_sensitive_data(self):
        """测试敏感数据遮罩."""
        assert mask_sensitive_data("1234567890") == "1234****7890"
        assert mask_sensitive_data("short") == "*****"
