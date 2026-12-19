# MoviePilot V3 插件仓库

本人的 MoviePilot V3 第三方插件仓库。

## 添加为插件市场

在 MoviePilot → 设置 → 插件 → 插件市场设置中添加：

```
https://github.com/yuanbaohz/MoviePilot-Plugins
```

保存后到插件市场搜索插件名安装即可。多个仓库地址用英文逗号分隔。

## 仓库结构

```
.
├── package.v3.json              # V3 插件市场索引
├── plugins.v3/                   # V3 插件源码
│   └── myplugin/                 # 目录名 = 插件类名小写
│       ├── __init__.py           # 插件主体
│       └── README.md             # 插件说明
└── icons/                        # 插件图标
```

## 添加新插件

1. 在 `plugins.v3/` 下新建目录，目录名为插件类名的小写形式
2. 在 `__init__.py` 中定义主类（继承 `_PluginBase`），填写 `plugin_*` 元数据
3. 在 `package.v3.json` 中增加以插件类名为键的条目，字段与代码元数据保持一致
4. 把图标放进 `icons/`（清单里 `icon` 填文件名或完整 URL）
5. 在真实 MoviePilot V3 宿主中加载验证

## 参考

- 插件开发指南（V3）：https://github.com/jxxghp/MoviePilot-Plugins/blob/main/docs/Plugin_Development.md
- 插件市场说明：https://wiki.movie-pilot.org/zh/plugin
