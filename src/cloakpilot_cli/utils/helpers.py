"""🛠️ 通用工具函数."""

import hashlib
import random
import string
from datetime import datetime
from typing import Optional


def generate_id(prefix: str = "id") -> str:
    """生成唯一ID.

    Args:
        prefix: ID前缀

    Returns:
        唯一ID字符串
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    random_suffix = "".join(random.choices(string.ascii_lowercase + string.digits, k=6))
    return f"{prefix}_{timestamp}_{random_suffix}"


def hash_string(input_string: str, algorithm: str = "md5") -> str:
    """计算字符串哈希值.

    Args:
        input_string: 输入字符串
        algorithm: 哈希算法 (md5/sha256/sha512)

    Returns:
        哈希值字符串
    """
    if algorithm == "md5":
        return hashlib.md5(input_string.encode()).hexdigest()
    elif algorithm == "sha256":
        return hashlib.sha256(input_string.encode()).hexdigest()
    elif algorithm == "sha512":
        return hashlib.sha512(input_string.encode()).hexdigest()
    else:
        raise ValueError(f"不支持的哈希算法: {algorithm}")


def format_bytes(size_bytes: int) -> str:
    """将字节数格式化为可读字符串.

    Args:
        size_bytes: 字节数

    Returns:
        格式化后的字符串
    """
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} PB"


def truncate_string(text: str, max_length: int = 100, suffix: str = "...") -> str:
    """截断字符串.

    Args:
        text: 原始字符串
        max_length: 最大长度
        suffix: 截断后缀

    Returns:
        截断后的字符串
    """
    if len(text) <= max_length:
        return text
    return text[: max_length - len(suffix)] + suffix


def is_valid_url(url: str) -> bool:
    """验证URL是否有效.

    Args:
        url: URL字符串

    Returns:
        是否有效
    """
    return url.startswith(("http://", "https://"))


def sanitize_filename(filename: str) -> str:
    """清理文件名，移除非法字符.

    Args:
        filename: 原始文件名

    Returns:
        清理后的文件名
    """
    invalid_chars = '<>:"/\\|?*'
    for char in invalid_chars:
        filename = filename.replace(char, '_')
    return filename.strip('. ')


def get_timestamp() -> str:
    """获取当前时间戳字符串.

    Returns:
        ISO格式时间戳
    """
    return datetime.now().isoformat()


def random_delay(min_seconds: float = 1.0, max_seconds: float = 3.0) -> float:
    """生成随机延迟时间.

    Args:
        min_seconds: 最小秒数
        max_seconds: 最大秒数

    Returns:
        随机秒数
    """
    return random.uniform(min_seconds, max_seconds)


def mask_sensitive_data(data: str, visible_chars: int = 4) -> str:
    """遮罩敏感数据.

    Args:
        data: 原始数据
        visible_chars: 可见字符数

    Returns:
        遮罩后的数据
    """
    if len(data) <= visible_chars * 2:
        return "*" * len(data)
    return data[:visible_chars] + "*" * (len(data) - visible_chars * 2) + data[-visible_chars:]
