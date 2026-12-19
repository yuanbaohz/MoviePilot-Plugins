# 我的插件（MyPlugin）

一个最小可运行的 MoviePilot V3 插件示例，演示标准生命周期与页面接口。

## 功能

- 配置页：启用开关 + 展示文本框
- 详情页：显示配置的文本

## 安装

在 MoviePilot → 设置 → 插件 → 插件市场设置中添加仓库地址：

```
https://github.com/yuanbaohz/MoviePilot-Plugins
```

保存后在插件市场搜索「我的插件」并安装、启用。

## 开发提示

- 主类 `MyPlugin` 对应插件 ID `MyPlugin`，目录名必须是类名的小写 `myplugin`
- `plugin_version` 必须与 `package.v3.json` 中的 `version` 一致
- 配置保存用 `update_config()`，数据用 `save_data()`，文件用 `get_data_path()`
- 新插件从 `app.sdk` 导入稳定接口，不要依赖 `app.core.*` / `app.helper.*` 等旧路径
