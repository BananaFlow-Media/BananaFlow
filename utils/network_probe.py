"""
utils/network_probe.py  –  Lightweight network reachability probe
=================================================================
Pure stdlib + httpx — zero GUI imports.  Used by core/offline_monitor.py
and can be reused by any other module that needs a connectivity check.
"""

from __future__ import annotations

from collections.abc import Callable

_PROBE_URLS = ("https://dns.google", "https://one.one.one.one")


def probe_network(
    timeout: float = 3.0,
    cancelled: Callable[[], bool] | None = None,
) -> bool:
    """Return whether an HTTPS probe host responded. False means unverified."""
    import httpx

    for url in _PROBE_URLS:
        if cancelled is not None and cancelled():
            return False
        try:
            # Any HTTPS response confirms reachability, even an HTTP error.
            # Fixed hosts and no redirects keep this probe independent of user URLs.
            httpx.head(url, timeout=timeout, follow_redirects=False)
        except (httpx.RequestError, ValueError):
            continue
        return True
    return False
