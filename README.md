# 少女前线故事版 · PS Vita

**简体中文** · [English](README.en.md) · [演示视频](https://www.bilibili.com/video/BV1myyTzhEHh) · [技术手册](docs/guides/vita.zh-CN.md)

在 PS Vita 上离线阅读《少女前线》剧情。本项目是 [haskou/gfl-psvita](https://github.com/haskou/gfl-psvita) 的非官方重构版，支持中文数据包、分支选项、自动播放、续读与收藏。**VPK 是播放器，不是原游戏客户端，也不包含剧情数据。**

**[下载 01.02 运行器 VPK](https://raw.githubusercontent.com/ATSPwang618/gfl-psvita-RE/master/realease/GFLVN0002-01.02-local.vpk)** · [SHA-256 校验](realease/SHA256SUMS.txt) · [安装包目录](realease/)

![主菜单：继续、收藏、设置及剧情分类](docs/screenshots/story-menu.jpg)

## 安装与升级

**已安装 `GFLVN0002`？** 先备份 `ux0:data/GirlsFrontline/` 下的 `progress.json` 和已有的 `resume.json`，再用 VitaShell 覆盖安装新版 VPK。旧版四文件数据包继续使用，无需重建、重传或解包。阅读设置的图标、按钮和预览插画已内置。

首次安装：

1. 用 VitaShell 安装 `GFLVN0002-01.02-local.vpk`，气泡名称为「少女前线故事版」。GitHub 源码压缩包不是安装包。
2. 将同一套、自己有权使用的四个数据文件直接放到下面的目录。不要再套一层文件夹。

```text
ux0:data/GirlsFrontline/
├── manifest.json
├── chapters.json
├── pack_index.json
└── data.gfpak
```

3. 可选：同目录添加 960×544 的 `title.jpg`，或将仓库的 [startup](data/startup/) 文件夹复制为 `ux0:data/GirlsFrontline/startup/`，启用开场图、可跳过的 OP 和循环标题音乐。没有 `title.jpg` 时尝试使用 LiveArea 背景。

出现双语数据提示图时，按 ○ 退出并检查路径、文件名及索引与数据包是否匹配。`GFLVN0001` 参考包来自上游，本仓库不分发该包；它的安装和进度目录与本版不同。[本地导入和打包说明](docs/guides/vita.zh-CN.md#3-从本地资源生成剧情包)

## 当前版本与上游

| 版本 | 说明 |
|---|---|
| **本仓库 01.02** | 保留中文气泡、无搜索框的列表和外置数据目录。阅读设置使用与主菜单统一的按键图标，增加可点按的音量条、开关和字号预览。 |
| [上游 v0.12.0](https://github.com/haskou/gfl-psvita/tree/3d41d7027e52a0a63de2ae885bf9ddb2806df415) | 上游已合入早期 RE 的多项改进。本版再同步其续读、收藏、七项阅读设置、可跳过的剧情过渡、背景和立绘预读，以及常用 BC 纹理筛选工具。 |
| [历史发布 v1.0（01.00）](https://github.com/ATSPwang618/gfl-psvita-RE/releases/tag/v1.0) | 早于此次同步，不含新版续读、收藏和设置页。要使用截图中的功能，请安装页首的 **01.02**。 |

语言由数据包决定。**继续**恢复最近一处未完成的对白页或选项及分支；从章节列表打开则从头播放。进入另一段剧情的首条对白或选项会替换旧续读点，读完对应剧情后清除。调整字号后可能重复少量文字。音乐从曲首重播，回顾不跨次恢复。

## 项目截图

以下为新版中文界面，主菜单见页首。

| Vita 主屏气泡 | LiveArea 启动页 |
|---|---|
| ![少女前线故事版气泡](docs/screenshots/home-bubble.jpg) | ![LiveArea 开始按钮](docs/screenshots/livearea.jpg) |
| **开场画面** | **小型活动列表** |
| ![开场画面](docs/screenshots/opening.jpg) | ![小型活动列表与海报](docs/screenshots/event-list.jpg) |
| **阅读设置** | **剧情播放** |
| ![设置、高对比度和音量调节](docs/screenshots/reader-settings.jpg) | ![中文对白、立绘和收藏操作](docs/screenshots/dialogue.jpg) |

![剧本窗口：滚动查看当前场景的对白](docs/screenshots/script.jpg)

## 操作

| 页面 | PS Vita |
|---|---|
| 主菜单 / 列表 | 方向键选择，× 确认，○ 返回上一级，□ 切换可标记项的已读状态 |
| 剧情 | × 或点按推进，也可跳过等待和过渡；R 切换收藏，□ 回顾，△ 自动，○ 隐藏或恢复界面，START 返回菜单 |
| 剧情选项 | 方向键选择，× 确认，START 返回菜单 |
| 阅读设置 | 上下选项，左右调节，× 增加或切换，□ 重置设置，○ 保存返回。支持点按箭头、音量条和开关 |
| 回顾 / 剧本 | 点剧情工具栏打开剧本，方向键滚动，○ 关闭 |
| OP | 触摸前屏或按 ○ 跳过视频；静态开场图不可跳过 |

字号支持 16–28 px，文字速度可选慢、标准、快或即时，自动播放为 1–10 倍。音乐与音效音量分别调整；高对比度使用黑底白字，减少动态效果可关闭剧情闪烁、晃动和部分动画。

## 性能、诊断与开发

- 兼容包支持 BC1/BC3（DXT1/DXT5），缺少对应纹理时回退到原图。按需分页、内存字体、音效缓存及分支音频预读用于减少等待，首次加载仍可能卡顿。
- 启动时一次性请求 CPU/GPU/BUS/XBAR **444/222/222/111 MHz**。VPK 请求 +109 MiB MAIN 模式，配置 320 MiB newlib 堆，不增加 CDRAM。
- 配置 CatLog 与 VitaDeck 后可筛选 `[GFLVN]`，不在 Vita 本机写日志。反馈问题请附版本、章节、具体操作和相关日志。
- [技术手册](docs/guides/vita.zh-CN.md)涵盖构建、中文导入、DXT、存档与验证限制。`runtime/` 为运行器，`src/gflvn/` 为解析器，`tools/` 为导入和打包工具，`tests/` 为回归测试。

原始代码遵循 [MIT](LICENSE)。游戏素材、名称和商标归各自权利人所有；详见[第三方许可与素材归属](THIRD_PARTY_NOTICES.md)。
