from typing import Any

from app.sdk.plugin import _PluginBase


class MyPlugin(_PluginBase):
    """最小可运行的 MoviePilot V3 插件示例。"""

    plugin_name = "我的插件"
    plugin_desc = "一个最小可运行的 MoviePilot V3 插件示例。"
    plugin_icon = "MyPlugin.png"
    plugin_version = "1.0.0"
    plugin_author = "yuanbaohz"
    author_url = "https://github.com/yuanbaohz"
    plugin_config_prefix = "myplugin_"
    plugin_order = 50
    auth_level = 1

    _enabled = False
    _message = "Hello MoviePilot"

    def init_plugin(self, config: dict | None = None) -> None:
        """读取配置，建立本次运行状态；允许重复调用。"""
        config = config or {}
        self._enabled = bool(config.get("enabled"))
        self._message = str(config.get("message") or "Hello MoviePilot")

    def get_state(self) -> bool:
        return self._enabled

    @staticmethod
    def get_command() -> list[dict[str, Any]]:
        return []

    def get_api(self) -> list[dict[str, Any]]:
        return []

    def get_form(self) -> tuple[list[dict], dict[str, Any]]:
        return [
            {
                "component": "VForm",
                "content": [
                    {"component": "VSwitch", "props": {"model": "enabled", "label": "启用插件"}},
                    {"component": "VTextField", "props": {"model": "message", "label": "展示文本"}},
                ],
            }
        ], {"enabled": False, "message": "Hello MoviePilot"}

    def get_page(self) -> list[dict]:
        return [{"component": "VAlert", "props": {"type": "info", "variant": "tonal", "text": self._message}}]

    def stop_service(self) -> None:
        self._enabled = False
