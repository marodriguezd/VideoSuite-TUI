# VideoSuite TUI

[![Python 3.14+](https://img.shields.io/badge/python-3.14+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/github/license/marodriguezd/VideoSuite-TUI)](LICENSE)
[![CI](https://github.com/marodriguezd/VideoSuite-TUI/actions/workflows/ci.yml/badge.svg)](https://github.com/marodriguezd/VideoSuite-TUI/actions/workflows/ci.yml)

VideoSuite TUI 通过 FFmpeg 剪切、分割、合并和压缩视频文件。它既可以作为基于 Textual 的终端应用运行，也可以作为基于 CustomTkinter 的桌面 GUI 运行，两种界面包含相同的四款工具：Clipper、Splitter、Merger 和 Compressor。

[English](README.md) · [Español](README_ES.md) · [Deutsch](README_DE.md) · [Français](README_FR.md) · [Italiano](README_IT.md) · **简体中文**

> 原名 Video-Slice-TUI。Video-Compressor-TUI 已在 0.2.0 版本中并入本套件，其仓库已经归档；批量压缩与转换现在都在这里。

![Hub 界面](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/hub.png)

## 下载

预构建的可执行文件附在 [Releases 页面](https://github.com/marodriguezd/VideoSuite-TUI/releases)的每个版本中：`VideoSuite-windows-x64.exe`、`VideoSuite-macos-arm64` 和 `VideoSuite-linux-x64`。无需安装 Python。

可执行文件不包含 FFmpeg。VideoSuite 调用系统中的 `ffmpeg` 和 `ffprobe`，因此请安装 FFmpeg（见“前提条件”），并确保两者都在 `PATH` 中。应用会在启动时检查，若缺失会给出提示。

## 前提条件

- Python 3.14 或更高版本（仅从源码运行时需要）
- FFmpeg，已安装并位于 `PATH` 中：
  - Windows：[gyan.dev](https://www.gyan.dev/ffmpeg/builds/)
  - macOS：`brew install ffmpeg`
  - Linux：`sudo apt install ffmpeg`

## 安装

克隆仓库并运行启动脚本。首次运行时，它会创建 `.venv` 并安装 Python 依赖。

```bash
git clone https://github.com/marodriguezd/VideoSuite-TUI.git
cd VideoSuite-TUI
./arranque.sh
```

如需手动配置环境，请运行 `uv sync`（uv 会根据 `uv.lock` 创建 `.venv`）。

## 使用

```bash
./arranque.sh            # TUI
./arranque.sh --gui      # 桌面 GUI

python src/main.py                       # TUI
python src/main.py --gui                 # 桌面 GUI
python src/main.py --tool clipper --video "/path/to/video.mp4"
python src/main.py --gui --tool splitter --video "/path/to/video.mp4"
```

| 参数 | 说明 |
|------|------|
| `--gui`、`-g` | 启动 GUI 而不是 TUI |
| `--tool <名称>` | 打开指定工具：`clipper`、`splitter`、`merger` 或 `compressor` |
| `--video <路径>` | 预加载一个视频文件（与 clipper 和 splitter 一起使用） |

两种界面都会打开系统原生的文件和文件夹选择器。在 TUI 中，如果 Tkinter 或桌面显示不可用，选择器会改为要求粘贴路径。在 Linux 上，请安装 Tkinter 以使用原生对话框（Debian/Ubuntu 为 `python3-tk`，Fedora 为 `python3-tkinter`，Arch Linux 为 `tk`）。

| 按键 | 操作 |
|------|------|
| `Tab` | 在控件之间切换 |
| `q` / `Esc` | 退出应用（Esc 会先关闭打开的对话框） |
| 鼠标 | 所有按钮和选项卡均支持完整点击 |

### 界面语言

TUI、桌面 GUI 和 CLI 支持 English、Español、Deutsch、Français、Italiano 和简体中文。语言来自已保存的 `language` 偏好设置，若无则回退到系统区域设置。将 `VIDEOSUITE_LANG` 设置为语言代码（`en`、`es`、`de`、`fr`、`it`、`zh`）可强制指定一种语言，也可以在任一界面的 Hub 中选择语言；更改将在应用下次启动时生效。

## 工具

### Hub

Hub 保存共享视频和共享导出文件夹。Clipper 和 Splitter 都从 Hub 读取这两项，因此一次选择即可供两个工具使用。Merger 和 Compressor 维护各自的文件队列，只从 Hub 读取导出文件夹。

### Clipper

在列表中定义时间范围，并将每个范围导出为单独的文件。范围可以通过流复制剪切，速度快且不重新编码；也可以通过重新编码实现逐帧精确的剪切。

![Clipper 工具](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/clipper.png)

### Splitter

将一个视频分割为等长的片段（以 MM:SS 或 HH:MM:SS 表示的间隔），或分割为目标数量的片段。片段会生成为范围列表，并像 Clipper 的范围一样导出。

![Splitter 工具](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/splitter.png)

### Merger

将多个视频文件排入队列、调整顺序，并使用 FFmpeg 的 concat 分离器将它们合并为一个文件。该队列属于 Merger：更改或清空 Hub 的共享视频不会影响它。

![Merger 工具](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/merger.png)

### Compressor

批量压缩或转换文件队列。添加文件或文件夹（子文件夹可选），选择输出格式（MP4、MKV、MOV 或 WEBM）、质量配置（CRF 19、23、26 或 30）、编码预设和文件名后缀（默认为 `_compressed`），然后运行批处理，并实时显示每个文件的进度。与 Merger 一样，Compressor 在自己的选项卡中维护自己的队列。

![Compressor 工具](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/compressor.png)

### 桌面 GUI

同一套件的桌面 GUI 版本（CustomTkinter）：

![Hub 界面（GUI）](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-hub.png)

![Clipper 工具（GUI）](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-clipper.png)

![Splitter 工具（GUI）](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-splitter.png)

![Merger 工具（GUI）](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-merger.png)

![Compressor 工具（GUI）](https://raw.githubusercontent.com/marodriguezd/VideoSuite-TUI/main/assets/gui-compressor.png)

## 测试

一条命令即可验证一切：`./gauntlet.sh` 会运行 ruff 格式检查、ruff lint、护栏测试和完整测试套件，CI 在每个拉取请求中运行的正是这条命令。最近一次已验证的运行（Python 3.14、Linux、Xvfb 下）：221 个通过，13 个跳过。

```bash
./gauntlet.sh
```

该套件涵盖时间解析、路径清理和 FFmpeg 命令构建（单元测试）、针对真实文件的 FFmpeg 操作（集成测试），以及 CLI 参数和导入（E2E 测试）。部分集成测试使用真实视频文件：将 `TEST_VIDEO_PATH` 设置为某个视频文件即可启用它们。

## 项目结构

```
VideoSuite-TUI/
├── src/
│   ├── main.py              # 统一入口
│   ├── logic/               # 核心处理逻辑
│   │   ├── time_utils.py    # 时间解析与格式化
│   │   ├── ffmpeg_utils.py  # FFmpeg 进程运行器
│   │   ├── ffmpeg_builder.py # FFmpeg 命令构建
│   │   ├── input_parsing.py # 粘贴路径的清理
│   │   ├── output_utils.py  # 输出路径校验
│   │   ├── split_utils.py   # 分割范围生成
│   │   └── models.py        # 领域模型
│   ├── i18n/                # 界面语言目录：en、es、de、fr、it、zh
│   └── ui/                  # 界面
│       ├── app.py           # Textual 应用
│       ├── screens/         # TUI 界面（hub + 四款工具）
│       ├── components/      # 共享的 TUI 组件与基础界面
│       ├── gui/             # CustomTkinter GUI（hub + 四款工具）
│       └── preferences.py   # 已保存的界面偏好设置
├── tests/                   # 单元、集成、E2E 和护栏测试
├── packaging/               # PyInstaller 构建脚本与发布说明
├── gauntlet.sh              # 唯一的验证命令
├── AGENTS.md                # 项目规范与 gauntlet 约定
├── arranque.sh              # 启动脚本（首次运行时创建 .venv）
├── uv.lock                  # 锁定的依赖（uv）
└── pytest.ini               # Pytest 配置
```

## 许可证

Copyright (C) 2026 Miguel Ángel Rodríguez Dalí (@marodriguezd)

本项目采用 GNU 通用公共许可证 v3.0（GPL-3.0-only）发布。详情见 [LICENSE](LICENSE) 文件。

---

*由 [marodriguezd](https://github.com/marodriguezd) 创建*
