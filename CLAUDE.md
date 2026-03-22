# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

俄罗斯方块桌面游戏，使用 Python + PyQt6 开发，采用护眼风格的视觉设计。

## Common Commands

```bash
# 运行游戏（使用虚拟环境）
cd tetris_game && venv/Scripts/python.exe tetris.py

# 安装依赖
pip install PyQt6

# 打包为 Windows 可执行文件
cd tetris_game && build.bat
```

## Architecture

主文件 `tetris_game/tetris.py` 包含所有代码，采用单文件架构。

### Core Classes

| Class | Description |
|-------|-------------|
| `TetrisGame` | 主窗口 (QMainWindow)，管理 UI 布局和键盘事件 |
| `Board` | 游戏板 (QFrame)，包含核心游戏逻辑和渲染 |
| `Tetromino` | 方块数据类，管理形状、旋转、位置 |
| `BagRandomizer` | 7-Bag 随机系统，确保每7个方块包含所有形状 |

### UI Components

| Class | Description |
|-------|-------------|
| `MiniPiecePreview` | NEXT 预览组件 |
| `HoldPiecePreview` | HOLD 预览组件 |

### Visual Effects (可选，当前已简化)

| Class | Description |
|-------|-------------|
| `ParticleSystem` | 背景粒子效果 |
| `ScanlineEffect` | CRT 扫描线模拟 |
| `GlitchEffect` | 故障效果 |

### Design System

颜色配置在文件顶部：
- `NEON_*`: 柔和霓虹颜色（已降低亮度）
- `DARK_BG`, `DARKER_BG`: 深蓝黑背景色
- `SHAPE_COLOR_SCHEMES`: 7种方块的颜色方案

### Key Game Features

- Hold 功能: 暂存当前方块 (C/Shift)
- Ghost 预览: 显示方块落点
- 3个 NEXT 预览
- 等级系统: 每10行升一级
- 计分: 1行=100, 2行=300, 3行=500, 4行=800 × 等级

## Sound Files

音效文件放在 `tetris_game/sounds/` 目录，支持但非必需：
- `clear.wav`, `drop.wav`, `rotate.wav`, `move.wav`, `gameover.wav`, `levelup.wav`, `hold.wav`
