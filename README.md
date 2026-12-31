# 飞虹无人机 V1 扩展（Mind+ Python 图形化编程）

飞虹无人机 **Mind+ V1.x（V1 版本）Python 积木模式** 扩展库，独立身份 `id: feihongdrone`、`author: YangAI`、当前版本 `1.0.1`，基于上游 `helloFly` V4.0（`python-hellofly-thirdex-V4.0.mpext`）整理为**纯源码 `.py`** 独立维护仓库，附带终端打印**去 ANSI 颜色控制码**优化（V1 终端与 Mind+ 输出窗口均无乱码），并补全了 `pyserial>=3.5` 依赖声明。

- **作者 / 联系**：`YangAI` · `mryangs.good@gmail.com`
- **扩展身份**：`id = "feihongdrone"`，`namespace feihongdrone`（V1 要求 namespace 与 `config.json` 的 `id` 一致）
- **许可证**：MIT（保留上游 `helloFly` 原作者玩物励志科技版权，详见 [LICENSE](./LICENSE)）
- **配套 V2 扩展**：独立的 Mind+ V2 扩展位于 `../ext2-py-feihongdrone`（`python-block` 模式，作者 `YangAI`、id `feihongdrone`）；本仓库只用于 V1 维护，两者互不覆盖。

## 仓库目录结构

```text
ext-feihongdrone/
├── config.json               # V1 配置：dir="python/"，asset.python.files 由脚本自动同步
├── README.md                 # 本说明与维护/双向同步指南
├── LICENSE                   # MIT（含上游原始版权声明）
├── .gitignore                # 忽略 __pycache__/、*.pyc 等（特意不忽略 .mpext）
├── tools/
│   └── package_mpext.py      # 一键同步 libraries.zip、files 列表并打包根目录 .mpext 的工具
├── yangai-feihongdrone-thirdex-V1.0.1.mpext  # 根级 .mpext，命名格式 <author小写>-<id>-thirdex-V<version>.mpext（V1 网络 git 加载必需）
└── python/
    ├── main.ts               # V1 积木定义与代码生成（namespace feihongdrone）
    ├── _images/
    │   ├── featured.png      # 扩展封面（600×372 飞虹无人机实物封面）
    │   └── icon.svg          # 积木图标（沿用上游）
    ├── _locales/
    │   ├── en.json           # 英文翻译（key 前缀 feihongdrone.，已补齐遗漏项）
    │   └── zh-cn.json        # {}（中文文案直接内联于 main.ts 与 _menus/index.json）
    ├── _menus/
    │   └── index.json        # 下拉菜单定义（上游原样 28 组，其中 27 组被积木引用）
    └── libraries/
        ├── driver.py         # 平台检测、串口/TCP 双路接收状态机与转发
        ├── flyData.py        # 遥测/视觉/载荷/消息协议解包
        ├── helloAi.py        # OpenFly AI（localhost:8004）轮询、识别与 TTS
        ├── helloFly.py       # order 指令集与 fly 控制类（含去 ANSI 的 showText 与 isOnlineMode）
        ├── mySerial.py       # USB VCP 串口扫描与带锁读写（依赖 pyserial）
        ├── tcpClient.py      # 带请求锁的本机 TCP 客户端
        ├── requirements.txt  # pyserial>=3.5（V1 依赖声明文件）
        └── libraries.zip     # 由脚本自动打包（内含上述 6 个 .py + requirements.txt，与 Mind+ 原生导出一致，勿手改）
```

### 库源码、libraries.zip 与根目录 `.mpext` 命名规范

- **纯 `.py` 源码维护，按原生结构打包**：上游原版 `libraries.zip` 里放的是绑定 **Python 3.8** 字节码格式的 `.pyc`（跨 Python 小版本易不兼容且难 diff）。本仓库直接维护并 diff `python/libraries/*.py` 纯源码（含去 ANSI 颜色码优化），打包时由脚本把这些 `.py` 与 `requirements.txt` 打进 `libraries.zip`（**内层是 `.py` 源码而非 `.pyc`**）。这与 Mind+ V1 右键导出 `.mpext` 的原生结构完全一致（`asset.python.files` 为 `_images`/`_locales`/`_menus` 资源加 `"libraries/libraries.zip"`）。
- **根目录 `.mpext` 文件名与位置都是硬性要求**：Mind+ V1 的「网络加载（Git 链接）」要求扩展包与 `config.json` 同级放在仓库根目录，且文件名必须严格为 **`<author小写>-<id>-thirdex-V<version>.mpext`**（例如当前为 `yangai-feihongdrone-thirdex-V1.0.1.mpext`）。若使用自定义名字（如 `feihongdrone.mpext`），网络 git 加载会失败。因此 `.gitignore` 特意不忽略 `.mpext`，且每次改源码或升版本后都必须运行打包脚本重新生成并提交（脚本会自动清理旧版本的 `.mpext`，避免根目录堆积多份包）。

## 加载与使用方法

前提环境：Windows 版 Mind+ V1.x（Python 图形化编程模式）。无人机链路依赖官方 OpenFly / 编队控制软件或 USB VCP 串口连接（本机 TCP `localhost:8003` 转发与串口通信）；AI 识别与语音功能另需本机运行 OpenFly AI 服务（`localhost:8004`）。

Python 依赖：`pyserial>=3.5` 已写入 [`python/libraries/requirements.txt`](./python/libraries/requirements.txt)，Mind+ 加载扩展时按 V1 机制识别并安装串口依赖（若本机环境已预装 pyserial 则直接可用）。

三种加载方式：

1. **本地调试加载（改代码后推荐）**：在 Mind+ V1 扩展管理中选择「本地加载 / 加载本地扩展」，选中本仓库根目录的 `config.json`。调试模式下修改 `python/` 下源码后可使用面板上的刷新按钮重新加载。
2. **本地包加载（非调试）**：直接选择根目录的 `yangai-feihongdrone-thirdex-V1.0.1.mpext` 导入安装。
3. **网络 Git 链接加载**：在 Mind+ V1 网络加载中填入本仓库 Git 地址 `https://github.com/YanYeung/ext-feihongdrone.git`。仓库根目录的 `.mpext` 已按 `<author小写>-<id>-thirdex-V<version>.mpext` 规范命名并与 `config.json` 同级，内部打包结构与 Mind+ 原生导出一致。

> 注意：本扩展 `namespace` 为 `feihongdrone`，而 Python 运行时库模块名仍叫 `helloFly`（如 `from helloFly import fly`），这是刻意保留的库接口名称，不要把库文件 `helloFly.py` 重命名成 `feihongdrone.py`。

## 积木说明

共 **71 个可见功能积木**、**11 条分隔线（`---`）**，分为 **12 个功能组**（上游 V4.0 本身不含独立的 `tts`/`aiInit` 积木：语音播报统一用「AI语音播报」，AI 初始化由 `fly` 构造函数自动完成）：

| 分组 | 数量 | 功能积木概览 |
| --- | --- | --- |
| 基础与运行控制 | 10 | 初始化无人机、运行线程、等待秒数、等待直到、在线运行模式、按键被按下、最大重发次数、清空控制台、计时器清零、计时器 |
| 飞行控制与参数 | 10 | 降落/刹车/悬停/急停/校准、起飞、自动等待、侧面光流开关、飞行模式、重心偏移、设置当前位置、标签间距、水平速度、垂直速度 |
| 移动与导航 | 8 | 向方向飞距离、飞行寻黑点、飞行寻色块、飞行寻标签、飞行跟随标签、从当前/目标位置移动、直达标签、直达坐标 |
| 环绕航迹 | 3 | 水平环绕、垂直环绕、正弦环绕 |
| 姿态与灯光 | 6 | 自转、航向角、高度、激光定高开关、翻滚、LED 灯光模式与颜色 |
| 机器视觉 | 6 | 检测模式、检测标签、检测色块/色线、检测面积范围、某方有线判断、目标检测判断 |
| 机头与传感器载荷 | 7 | 锁定/解锁机头、激光发射、电磁铁、舵机角度、障碍物距离、色块属性、无人机传感器读数 |
| 扩展载荷与消息 | 6 | 电子开关、电子秤读数、射击成绩、发送消息、读取消息、清除消息 |
| 相机与照片回传 | 4 | 镜头角度、拍照/识别与保存模式、回传保存的照片、图片回传成功 |
| 红外与 OLED | 3 | 红外协议发送、OLED 字符串显示、OLED 清屏/生效 |
| AI 与语音 | 7 | AI 识别（含拍照回传模式）、AI 识别完成、AI 照片读取完成、目标数量、第 N 个目标属性（含「朝向」）、AI 语音播报、AI 语音识别结果 |
| 结束 | 1 | 程序结束（`fh.sleep(-1)`） |

**下拉菜单**：`_menus/index.json` 保持上游原样共 **28 组**菜单定义，其中 **27 组**被积木实际引用（`robotArmRecordMode` 为上游保留的未引用菜单定义，保留不影响加载）；常用菜单包括 `switch`/`switch1`（开关/自动）、`flyMode`（光流定位/标签定位/自主巡线）、`flyCtrl`（降落/刹车/悬停/急停/校准）、`dir0`/`dir1`（前后左右及斜向）、`ledMode`、`mvMode`、`flySensor`（含标签、二维码、姿态角、坐标、误差、电压）、`photoMode`/`savePhotoMode`/`aiPhotoMode`、`objectDetails`（含朝向）等。

## 版本更新与后续同步流程（重点）

### A. 日常修改 V1 并重新打包

1. **改源码**：
   - 积木文字、参数或代码生成 → 编辑 `python/main.ts`（保持 `namespace feihongdrone` 与 `config.json.id` 一致；Python `import` 仍用 `from helloFly import ...`）。
   - 下拉菜单显示文字或取值 → 编辑 `python/_menus/index.json`（显示文字与值分开维护）。
   - 英文文案 → 编辑 `python/_locales/en.json`（key 格式为 `feihongdrone.<函数名>|block` 和 `feihongdrone.<菜单名>.<中文项>|menu`）；中文内联在 `main.ts` / `_menus` 中，`_locales/zh-cn.json` 保持 `{}`。
   - Python 运行库 → 编辑 `python/libraries/*.py`；第三方 pip 依赖只写 `python/libraries/requirements.txt`（或按需同步维护 `config.json.asset.python.dependencies`）。
2. **升版本号**：编辑根 `config.json` 的 `version`，按三段式数字递增（如 `1.0.0` → `1.0.1` 修复、`1.1.0` 新增兼容功能），并在本 README「版本变更记录」补一行说明。
3. **一键同步 `files` 并重打包 `.mpext`**（在仓库根目录执行）：

   ```bash
   python tools/package_mpext.py
   ```

   该脚本会先把 `python/libraries/` 下的 `.py` 与 `requirements.txt` 打包成 `python/libraries/libraries.zip`（排除 `.pyc`/`__pycache__`），按 Mind+ 原生导出格式更新 `config.json` 的 `asset.python.files`（各资源文件 + `libraries/libraries.zip`），清理旧版本的 `.mpext` 并生成新命名的根目录 `<author小写>-<id>-thirdex-V<version>.mpext`（例如下次升到 `1.0.2` 时会自动生成 `yangai-feihongdrone-thirdex-V1.0.2.mpext` 并删掉 `1.0.1` 的旧包）。
4. **检查与分发**：先在 Mind+ V1 用本地 `config.json`（或新 `.mpext`）加载自测，然后提交 Git（`git add . && git commit -m "..."`）并 `git push` 到 `origin main`（远端根目录 `.mpext` 同步更新后，网络 git 加载拉到的才是最新版）。切勿提交 `.pyc` 或 `__pycache__`。

### B. V1 与 V2（`ext2-py-feihongdrone`）双向同步方法

- **V1 → V2 同步（例如 V1 上游出新版或你改了 V1）**：
  1. 对比 V1 `python/main.ts`（函数名、`blockType`、`block` 文案、参数 `defl`/`shadow`/`params.min/max`、`options` 菜单名、`Generator.addCode/addImport` 代码模板）与 V2 的 `extension/index.js`（`opcode`、`blockType`、`text`、`arguments`）和 `extension/func.js`（`method(generator, block, parameter)` 返回值）。
  2. 菜单对照 `_menus/index.json` ↔ V2 `_getMenus()`；语言 key 对照 `python/_locales/en.json`（`feihongdrone.xxx|block`）与 V2 `extension/locales/{zh-cn,en}.json`（`feihongdrone.block.xxx` / `feihongdrone.menu.*`），两个语言 JSON 的 key 集合必须严格相等。
  3. 代码生成差异：V1 的 `Generator.addCode` 对应 V2 COMMAND 直接 `return code` 字符串，REPORTER/BOOLEAN 在 V2 返回 `[code, generator.ORDER_ATOMIC]`；`Generator.addImport` 对应 V2 `generator.addImport`。
  4. 库同步：V1 `python/libraries/*.py` 与 V2 `extension/public/libraries/*.py` 目前使用同一套源码，直接逐文件比对 SHA-256 或文本 diff 即可双向复制（复制后 V2 重新 `npm run build`）。
- **V2 → V1 反向同步（如在 V2 修了 bug）**：把 V2 `extension/func.js` 中修改的方法逻辑翻译回 V1 `Generator.addCode`/`addImport` 写入 `main.ts`，同步 `_locales` 文案与 `_menus` 菜单值，并按上面 A 节升版本 + 运行 `python tools/package_mpext.py` 重新打包。

## 版本变更记录

- **1.0.1**（2026-12-31）
  - 视觉区分优化：积木颜色由原版纯蓝 `#0000FF` 微调为明快的天青蓝 `#1678D1`；积木前图标与分类图标由原版位图飞机轮廓改为全新绘制的简洁**四旋翼无人机矢量图标**（纯 SVG 路径，小尺寸更清晰，无内嵌位图）。
  - 打包脚本同步按 Mind+ V1 原生导出结构生成 `libraries.zip` 与 `<author小写>-<id>-thirdex-V<version>.mpext`，满足网络 git 加载要求。

- **1.0.0**（2026-12-31）
  - 首次整理为独立的飞虹无人机 V1 完整源码仓库：`id="feihongdrone"`、`author="YangAI"`、`namespace feihongdrone`，首版基于上游 helloFly V4.0 功能（71 个可见功能积木、11 条分隔线），与 V2 飞虹无人机扩展身份一致。
  - 用与上游 Python 3.8 `.pyc` 字节码等价的 6 个纯 `.py` 源码替代原 `.pyc` 字节码库（打包进 `libraries.zip` 时仍是纯 `.py`），并附带 `showText` **去 ANSI 颜色控制码**优化，避免终端出现颜色转义乱码。
  - 补齐 `python/libraries/requirements.txt`（`pyserial>=3.5`）；`en.json` key 前缀统一为 `feihongdrone.` 并补齐 `dir1` 斜向箭头与「朝向」的英文 key；封面统一使用飞虹无人机 600×372 实物封面。
  - 新增 `tools/package_mpext.py` 一键维护 `libraries.zip`、`asset.python.files` 与根目录规范命名的 `yangai-feihongdrone-thirdex-V<version>.mpext`（与 Mind+ V1 原生导出结构逐项核对一致，满足网络 git 加载要求）。

## 许可与致谢

本项目采用 [MIT License](./LICENSE) 开源，保留上游 `helloFly` 项目的原始 MIT 版权声明（Copyright (c) 2026 玩物励志科技，上游地址：https://gitee.com/huachengjun/hello-fly ），并感谢上游作者在飞虹无人机控制与协议库上的工作。本仓库在此基础上做独立身份适配、纯源码化与终端输出优化，由 `YangAI`（`mryangs.good@gmail.com`）维护。
