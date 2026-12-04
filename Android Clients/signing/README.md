# 签名密钥

`repack.jks` 是本项目分发的 Android 安装包的**唯一身份**。所有历史版本、全部架构都用它签名，因此它可以覆盖升级。

## 参数

| 项 | 值 |
|---|---|
| 文件 | `repack.jks`（PKCS12） |
| 别名 alias | `plexrepack` |
| 密钥库口令 | `android` |
| 密钥口令 | `android` |
| 密钥算法 | 2048 位 RSA，SHA256withRSA |
| 主体 | `CN=Plex Repack, O=Repack, C=CN` |
| 有效期 | 2026-12-04 至 2054-04-21 |
| SHA-256 指纹 | `C3:31:4D:2E:7E:89:2F:0D:44:1D:89:D2:10:A5:FC:F8:69:73:DB:32:5D:AD:EB:CD:3F:F0:1F:C4:5A:E8:64:44` |
| 文件 SHA-256 | `e2595ad72d87cabe7e4e82a27eb128aa52edb57e48e2fd4c3089927ddc95f6ed` |

核对指纹：

```bash
keytool -list -v -keystore repack.jks -storepass android | grep SHA256
```

## 签名命令

```bash
apksigner sign \
  --ks repack.jks --ks-pass pass:android --key-pass pass:android \
  --ks-key-alias plexrepack \
  --v1-signing-enabled true --v2-signing-enabled true --v3-signing-enabled true \
  --out out/Plex-<版本>-<架构>-zh.apk out/aligned-<架构>.apk
```

签完删掉 `*.idsig`（v4 签名副产物，侧载不需要）。

## 为什么放进仓库

换密钥的代价是**所有用户必须卸载重装**，而且卸载会清空 App 数据（登录态、播放记录缓存）。放在仓库里，任何一次重打包 —— 包括由 AI 按 `METHODOLOGY.md` 复现的构建 —— 都能拿到同一把密钥，装上去就是普通升级。

## ⚠️ 这是公开仓库，密钥等于公开

密钥与口令都在公开仓库里，意味着**任何人都能签出一个和本包签名一致的 APK**。风险是：攻击者做一个恶意包，签名后伪装成"新版本"发出去，安装时系统认为是同一应用的升级，不会报签名冲突。

所以侧载这类包时，请养成一个习惯：

```bash
# 只装自己签的包：核对证书指纹是否等于上面那个 SHA-256
apksigner verify --print-certs Plex-xxx.apk | grep SHA-256
```

指纹一致才是本项目产物。不一致就是别人签的，不管文件名多像。

如果你更在意这一点，可以把本仓库设为私有 —— 密钥继续留在仓库里，只有自己能取到，重打包流程不受任何影响。这比"密钥不进仓库、只放本地备份"更安全，也更不容易丢。
