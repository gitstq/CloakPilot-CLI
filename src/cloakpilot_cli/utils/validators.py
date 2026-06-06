"""✅ 数据验证工具."""

import re
from typing import Optional


class ValidationError(Exception):
    """验证错误异常."""
    pass


def validate_url(url: str) -> bool:
    """验证URL格式.

    Args:
        url: URL字符串

    Returns:
        是否有效

    Raises:
        ValidationError: URL格式无效
    """
    pattern = re.compile(
        r'^https?://'
        r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|'
        r'localhost|'
        r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'
        r'(?::\d+)?'
        r'(?:/?|[/?]\S+)$', re.IGNORECASE
    )

    if not pattern.match(url):
        raise ValidationError(f"无效的URL格式: {url}")
    return True


def validate_proxy(proxy: str) -> bool:
    """验证代理服务器地址.

    Args:
        proxy: 代理地址

    Returns:
        是否有效

    Raises:
        ValidationError: 代理格式无效
    """
    pattern = re.compile(
        r'^(http|https|socks4|socks5)://'
        r'(?:\S+:\S+@)?'
        r'[\w.-]+:\d+$'
    )

    if not pattern.match(proxy):
        raise ValidationError(f"无效的代理格式: {proxy}")
    return True


def validate_fingerprint_id(fp_id: str) -> bool:
    """验证指纹ID格式.

    Args:
        fp_id: 指纹ID

    Returns:
        是否有效

    Raises:
        ValidationError: ID格式无效
    """
    if not fp_id.startswith("fp_"):
        raise ValidationError(f"指纹ID必须以 'fp_' 开头: {fp_id}")
    if len(fp_id) < 10:
        raise ValidationError(f"指纹ID长度不足: {fp_id}")
    return True


def validate_viewport(width: int, height: int) -> bool:
    """验证视口尺寸.

    Args:
        width: 宽度
        height: 高度

    Returns:
        是否有效

    Raises:
        ValidationError: 尺寸无效
    """
    if width < 320 or width > 7680:
        raise ValidationError(f"视口宽度必须在 320-7680 之间: {width}")
    if height < 240 or height > 4320:
        raise ValidationError(f"视口高度必须在 240-4320 之间: {height}")
    return True


def validate_timeout(timeout: int) -> bool:
    """验证超时时间.

    Args:
        timeout: 超时时间(毫秒)

    Returns:
        是否有效

    Raises:
        ValidationError: 超时时间无效
    """
    if timeout < 1000 or timeout > 300000:
        raise ValidationError(f"超时时间必须在 1000-300000ms 之间: {timeout}")
    return True


def validate_rate_limit(requests_per_minute: int) -> bool:
    """验证请求频率限制.

    Args:
        requests_per_minute: 每分钟请求数

    Returns:
        是否有效

    Raises:
        ValidationError: 频率无效
    """
    if requests_per_minute < 1 or requests_per_minute > 1000:
        raise ValidationError(f"请求频率必须在 1-1000 之间: {requests_per_minute}")
    return True
