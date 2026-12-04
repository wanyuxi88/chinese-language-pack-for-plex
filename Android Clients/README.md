# Plex for Android 中文译文

Plex Android 客户端（`com.plexapp.android`）界面的简体中文译文，与 `Web Clients/zh.json`、`Plex Media Server/plex.po` 共用本仓库的术语表。

- 对应版本：**Plex for Android 2026.24.0**（versionCode `971050620`）
- 条目数：**2439**
- 最后更新：2026-12-05

## 这个目录里的文件

| 文件 | 说明 |
|---|---|
| `zh.json` | 标准译文文件，`消息 ID → 中文`，可直接作为 formatjs 的 `messages` 使用 |
| `catalog.csv` | 人工对照表：ID、英文原文、官方中文、本包译文、来源、备注 |

## 为什么和 Web 端格式不一样

Android 端的文案**不在 Android 资源表里**（`resources.arsc` 那 626 条全是 AppCompat / RN / Glide 的库存文案），而是编译进 Hermes 字节码 `assets/index.android.bundle` 的 react-intl 消息目录，共两套：

| 键形式 | 数量 | 示例 | 来源 |
|---|---|---|---|
| 哈希 ID | 2118 | `+0GwUq` | formatjs 编译期按内容生成的短 ID |
| 语义 key | 321 | `Add to favorites action label` | 手写的描述性 key |

两套都放在同一个 `zh.json` 里，键不冲突。

## 与官方中文的关系

Plex 官方其实**已经内置了简体中文**（2098 + 320 = 2418 条），但：

1. 译法与本仓库术语表不一致 —— 官方用「媒体库」「待看清单」「添加到 Plex Home」，术语表定为「资料库」「关注列表」「添加到 Plex 家庭」；
2. 有 21 条新增文案官方漏译（`Album Gain`、`Channels`、`Sample Rate` 等音频技术项）。

所以本文件的构成是：

| 来源 | 条数 | 说明 |
|---|---|---|
| 沿用官方 | 2182 | 与术语表不冲突，原样保留 |
| 按术语表替换 | 222 | 主要是 `Library`/`Watchlist`/`Plex Pass` 一类 |
| 格式重排 | 12 | `E{episodeNumber}` → `第 {N} 集`、`{formattedDate} at {time}` → 去掉 `at` |
| 本次补译 | 21 | 官方缺失的音频技术项 |
| 冲突决议 | 2 | 两个 key 共用同一字符串对象，只能取一个译法 |

## 已知限制

- `zh.json` 里的 21 条补译**无法写入 APK**：它们对应的 key 在官方中文消息对象里根本没有槽位，Hermes 的 object buffer 长度固定，追加会移动后续所有段。这些条目在客户端上仍显示英文，等 Plex 官方补翻后即可生效。
- Android 端无法像 Web 端那样"丢个 json 文件就生效"，译文必须编译进字节码。分发时给的是重打包的 APK。

## 升级到新版本时怎么更新

```bash
# 1. 从新版 apkm 里取出 base.apk，解出 bundle
unzip -o plex.apkm base.apk split_config.arm64_v8a.apk split_config.zh.apk split_config.xxhdpi.apk
unzip -o base.apk assets/index.android.bundle

# 2. 用 hermes-dec 反汇编，找出新的消息目录对象（每语言一个大对象）
pip install hermes-dec
hbc-disassembler assets/index.android.bundle dis.hasm

# 3. 提取英文与官方中文目录，与 zh.json 比对
#    新增的 key 补译，消失的 key 删除，改动的 key 复核

# 4. 注入并重打包（见仓库外的打包文档）
```

对比脚本思路：把 `zh.json` 的键集合与新版本官方中文对象的键集合求差集，差集即"新增待译"、反向差集即"已废弃"。

## 术语

一律遵循仓库根目录的 [`GLOSSARY.md`](../GLOSSARY.md)。本文件已按该表校对，与 Web 端保持同译：

| 英文 | 译法 |
|---|---|
| Library | 资料库 |
| Watchlist | 关注列表 |
| TV Show | 电视节目 |
| Episode | 剧集 / 第 N 集 |
| Extra(s) | 额外内容 |
| Track | 曲目 |
| Loudness | 响度 |
| Plex Pass | Plex 通行证 |
