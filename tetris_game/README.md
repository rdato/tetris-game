# 🎮 俄罗斯方块 | Tetris

[中文](#中文) | [English](#english)

---

<a name="中文"></a>

## 中文

一个使用 Python + PyQt6 开发的经典俄罗斯方块桌面游戏。

### 游戏特性

- ✅ 10×20 标准游戏网格
- ✅ 7 种经典方块形状（I, J, L, O, S, T, Z）
- ✅ 精美的视觉效果和渐变色彩
- ✅ 投影预览（显示落点位置）
- ✅ 下一个方块预览
- ✅ 等级系统和速度递增
- ✅ 计分系统
- ✅ 消行闪烁特效
- ✅ 音效支持（可选）
- ✅ 暂停/重新开始功能

### 运行要求

- Python 3.10+
- PyQt6

### 快速开始

#### 方式一：直接运行

```bash
# 安装依赖
pip install PyQt6

# 运行游戏
python tetris.py
```

#### 方式二：使用虚拟环境（推荐）

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
.\venv\Scripts\activate

# 安装依赖
pip install PyQt6

# 运行游戏
python tetris.py
```

### 打包成 EXE

```bash
# 安装打包工具
pip install pyinstaller

# 打包
pyinstaller --clean --name "Tetris" --windowed --onefile tetris.py

# 生成的 exe 文件在 dist 文件夹中
```

### 操作说明

| 按键 | 功能 |
|:----:|------|
| ← → | 左右移动 |
| ↑ | 旋转方块 |
| ↓ | 加速下落 |
| 空格 | 直接落下（硬降） |
| P | 暂停/继续 |
| R | 重新开始 |
| M | 静音/开启音效 |

### 计分规则

| 消除行数 | 基础分数 |
|:--------:|:--------:|
| 1 行 | 100 分 |
| 2 行 | 300 分 |
| 3 行 | 500 分 |
| 4 行 (Tetris!) | 800 分 |

- 实际得分 = 基础分数 × 当前等级
- 硬降额外加分：每下落一格 +2 分
- 每消除 10 行升一级

### 音效说明

将 `.wav` 格式的音效文件放入 `sounds/` 文件夹：

| 文件名 | 触发时机 |
|:------:|----------|
| `clear.wav` | 消除行时 |
| `drop.wav` | 方块落地时 |
| `rotate.wav` | 旋转方块时 |
| `move.wav` | 左右移动时 |
| `gameover.wav` | 游戏结束时 |
| `levelup.wav` | 等级提升时 |

> 如果没有音效文件，游戏仍可正常运行。

---

<a name="english"></a>

## English

A classic Tetris desktop game built with Python + PyQt6.

### Features

- ✅ 10×20 standard game grid
- ✅ 7 classic tetromino shapes (I, J, L, O, S, T, Z)
- ✅ Beautiful visual effects with gradient colors
- ✅ Ghost piece preview (shows landing position)
- ✅ Next piece preview
- ✅ Level system with increasing speed
- ✅ Score system
- ✅ Line clear flash effects
- ✅ Sound effects support (optional)
- ✅ Pause/Restart functionality

### Requirements

- Python 3.10+
- PyQt6

### Quick Start

#### Option 1: Run Directly

```bash
# Install dependencies
pip install PyQt6

# Run the game
python tetris.py
```

#### Option 2: Use Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\activate

# Install dependencies
pip install PyQt6

# Run the game
python tetris.py
```

### Build EXE

```bash
# Install PyInstaller
pip install pyinstaller

# Build
pyinstaller --clean --name "Tetris" --windowed --onefile tetris.py

# The exe file will be in the dist folder
```

### Controls

| Key | Action |
|:---:|--------|
| ← → | Move left/right |
| ↑ | Rotate |
| ↓ | Soft drop |
| Space | Hard drop |
| P | Pause/Resume |
| R | Restart |
| M | Mute/Unmute |

### Scoring

| Lines Cleared | Base Score |
|:-------------:|:----------:|
| 1 line | 100 |
| 2 lines | 300 |
| 3 lines | 500 |
| 4 lines (Tetris!) | 800 |

- Final score = Base score × Current level
- Hard drop bonus: +2 points per cell dropped
- Level up every 10 lines cleared

### Sound Effects

Place `.wav` sound files in the `sounds/` folder:

| Filename | Trigger |
|:--------:|---------|
| `clear.wav` | Line cleared |
| `drop.wav` | Piece locked |
| `rotate.wav` | Piece rotated |
| `move.wav` | Piece moved |
| `gameover.wav` | Game over |
| `levelup.wav` | Level up |

> The game works without sound files.

---

## License

MIT License

---

🎮 **Enjoy the game! | 祝游戏愉快！**
