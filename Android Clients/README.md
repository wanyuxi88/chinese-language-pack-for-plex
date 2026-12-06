# Plex for Android 中文译文

Plex Android 客户端（`com.plexapp.android`）界面的简体中文译文，与 `Web Clients/zh.json`、`Plex Media Server/plex.po` 共用本仓库的术语表。

- 对应版本：**Plex for Android 2026.24.0**（versionCode `971050620`）
- 条目数：**2439**
- 最后更新：2026-12-05

## 文件

| 文件 | 说明 |
|---|---|
| `zh.json` | 标准译文文件，`消息 ID → 中文`，可直接作为 formatjs 的 `messages` 使用 |
| `catalog.csv` | 人工对照表：ID、键类型、英文原文、官方中文、本包译文、来源、备注 |
| [`METHODOLOGY.md`](METHODOLOGY.md) | **完整方法论**：翻译规范、条目分类规则、字节码提取与注入的硬约束、校验清单、升级流程 |
| [`signing/`](signing/README.md) | 重打包所用的签名密钥与证书指纹，保证新包能覆盖升级 |

## 为什么和 Web 端格式不一样

Android 端的文案**不在 Android 资源表里**，而是编译进 Hermes 字节码 `assets/index.android.bundle` 的 react-intl 消息目录，共两套键：

| 键形式 | 数量 | 示例 | 来源 |
|---|---|---|---|
| 哈希 ID | 2118 | `+0GwUq` | formatjs 编译期按内容生成的短 ID |
| 语义 key | 321 | `Add to favorites action label` | 手写的描述性 key |

两套都放在同一个 `zh.json` 里，键不冲突。

**因此 Android 端无法通过替换文件生效** —— `assets/` 里没有任何语言包文件，原生 `resources.arsc` 的 505 条字符串全是 AppCompat / Cast SDK / Material 的库存文案。译文必须注入字节码，分发时给的是重打包的 APK。原因与验证方法见 [`METHODOLOGY.md` §1](METHODOLOGY.md)。

## 与官方中文的关系

Plex 官方**已内置简体中文**（2418 条），但：

1. 少量页面与主界面用词不一致 —— 官方主界面是「媒体库」「待看清单」，另有十余处旧页面写「资料库」「关注列表」；`Plex Home` 一律译「Plex 家庭」；
2. 有 21 条新增文案官方漏译（`Album Gain`、`Channels`、`Sample Rate` 等音频技术项）。

本文件的构成：

| 来源 | 条数 | 说明 |
|---|---:|---|
| 沿用官方 | 2182 | 与术语表不冲突，原样保留 |
| 按术语表替换 | 222 | 主要是 `Library` / `Watchlist` / `Plex Pass` 一类 |
| 格式重排 | 12 | `E{episodeNumber}` → `第 {N} 集`、`{formattedDate} at {time}` → 去掉 `at` |
| 本次补译 | 21 | 官方缺失的音频技术项（18 条已注入，3 条为品牌名与国际单位符号，保留原文） |
| 冲突决议 | 2 | 两个 key 共用同一字符串对象，只能取一个译法 |
| 仅有默认值 | 2 | 纪念日卡片复数文案，任何语言目录都没有，改写 `defaultMessage` |

## 已知限制

- `zh.json` 里的 21 条补译中，18 条已按 `METHODOLOGY.md` §6.7 的方式注入（改写 `defaultMessage`），代价是这些词在所有语言环境下都显示中文。剩下 3 条按规范保留原文：`UltraBlur`（Plex 功能名）、`{value} LUFS` 与 `{value} LU`（国际单位符号，中文界面同样这样写）。
- 纪念日卡片的两条复数文案（`{count, plural, ...}`）任何语言目录里都没有，同样走 `defaultMessage` 改写，已译为「发布于 # 年前」「# 年前」。
- 播放器「显示模式」的三个选项（`Letterbox` / `Stretch` / `Zoom`）从来没被任何语言翻译过，只存在于 `defaultMessage`。已按 `METHODOLOGY.md` §6.7 的特殊路径改写为「原始 / 拉伸 / 缩放」，代价是这三个词在所有语言环境下都显示中文。
- 「开源许可」页的 FreeType 许可证文本被截断，用作变长译文的腾挪空间，该页显示一句中文提示。
- 自签证书，安装前需卸载官方版，之后无法通过 Play 商店升级。密钥随仓库提供（[`signing/`](signing/README.md)），后续版本可覆盖升级；侧载前请核对证书指纹。

## 翻译与更新

**按 [`METHODOLOGY.md`](METHODOLOGY.md) 执行。** 该文档是本目录的操作规范，包含：

- 翻译规范（术语、语气、长度预算、ICU 占位符、标点排版、禁忌）
- 条目分类判定顺序（冲突决议 → 补译 → 格式修正 → 术语替换 → 沿用官方）
- 字节码提取流程（反汇编、语言对象识别、对照表生成）
- 注入硬约束（文件长度不可变、表项位布局、子串共享、腾挪策略）
- 三道校验清单（译文层 / 字节码层 / 安装包层）
- 新版本升级的差集处理与三项必查

仓库不含任何构建脚本 —— 按文档规则现写现用，避免工具随版本漂移而失效。

## 术语

一律遵循仓库根目录的 [`GLOSSARY.md`](../GLOSSARY.md)。安卓端高频词对照：

| 英文 | 译法 |
|---|---|
| Library | 媒体库 |
| Watchlist | 待看清单 |
| TV Show | 电视节目 |
| Episode | 剧集 / 第 N 集 |
| Extra(s) | 额外内容 |
| Track | 曲目 |
| Loudness | 响度 |
| Plex Pass | Plex 通行证 |
