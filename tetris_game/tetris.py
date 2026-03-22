"""
俄罗斯方块游戏 - Windows 桌面版
使用 Python + PyQt6 开发
Retro-Futurism 版：赛博朋克/霓虹街机风格
- CRT扫描线效果
- 霓虹发光特效
- 故障动画效果
- 像素风格字体
"""

import sys
import os
import random
import math
from PyQt6.QtWidgets import (QMainWindow, QFrame, QLabel, QApplication,
                              QVBoxLayout, QWidget, QHBoxLayout, QGraphicsDropShadowEffect)
from PyQt6.QtCore import Qt, QTimer, QRect, QUrl, QPointF, QRectF
from PyQt6.QtGui import (QPainter, QColor, QFont, QLinearGradient, QPen,
                          QRadialGradient, QPainterPath, QBrush, QConicalGradient)
from PyQt6.QtMultimedia import QSoundEffect


# ============================================
# RETRO-FUTURISM 设计系统 - 颜色配置（柔和护眼版）
# ============================================
# 柔和霓虹色彩 - 大幅降低亮度，护眼
NEON_CYAN = QColor(40, 120, 140)      # 柔和青色
NEON_PINK = QColor(120, 80, 120)      # 柔和粉色
NEON_PURPLE = QColor(100, 80, 130)    # 柔和紫色
NEON_BLUE = QColor(60, 100, 150)      # 柔和蓝色
NEON_ORANGE = QColor(150, 100, 50)    # 柔和橙色
NEON_GREEN = QColor(60, 130, 90)      # 柔和绿色
NEON_RED = QColor(150, 70, 80)        # 柔和红色
NEON_YELLOW = QColor(150, 140, 60)    # 柔和黄色

# 背景色 - 深蓝黑色调，纯色无渐变
DARK_BG = QColor(12, 15, 22)          # 深蓝灰背景
DARKER_BG = QColor(8, 10, 15)         # 更深的背景
GRID_COLOR = QColor(25, 30, 40)       # 网格线颜色


# 资源路径处理（支持打包后的路径）
def resource_path(relative_path):
    """获取资源文件的绝对路径，兼容开发环境和打包后环境"""
    if hasattr(sys, '_MEIPASS'):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)


# 方块形状定义 - 7种经典形状 (I, J, L, O, S, T, Z)
SHAPES = [
    # I 形状
    [
        [[1, 1, 1, 1]],
        [[1], [1], [1], [1]],
        [[1, 1, 1, 1]],
        [[1], [1], [1], [1]]
    ],
    # J 形状
    [
        [[1, 0, 0], [1, 1, 1]],
        [[1, 1], [1, 0], [1, 0]],
        [[1, 1, 1], [0, 0, 1]],
        [[0, 1], [0, 1], [1, 1]]
    ],
    # L 形状
    [
        [[0, 0, 1], [1, 1, 1]],
        [[1, 0], [1, 0], [1, 1]],
        [[1, 1, 1], [1, 0, 0]],
        [[1, 1], [0, 1], [0, 1]]
    ],
    # O 形状
    [
        [[1, 1], [1, 1]],
        [[1, 1], [1, 1]],
        [[1, 1], [1, 1]],
        [[1, 1], [1, 1]]
    ],
    # S 形状
    [
        [[0, 1, 1], [1, 1, 0]],
        [[1, 0], [1, 1], [0, 1]],
        [[0, 1, 1], [1, 1, 0]],
        [[1, 0], [1, 1], [0, 1]]
    ],
    # T 形状
    [
        [[0, 1, 0], [1, 1, 1]],
        [[1, 0], [1, 1], [1, 0]],
        [[1, 1, 1], [0, 1, 0]],
        [[0, 1], [1, 1], [0, 1]]
    ],
    # Z 形状
    [
        [[1, 1, 0], [0, 1, 1]],
        [[0, 1], [1, 1], [1, 0]],
        [[1, 1, 0], [0, 1, 1]],
        [[0, 1], [1, 1], [1, 0]]
    ]
]

# 柔和方块颜色配置 - 降低亮度
SHAPE_COLOR_SCHEMES = [
    {'main': QColor(0, 180, 200), 'light': QColor(100, 200, 220), 'dark': QColor(0, 130, 150), 'glow': QColor(0, 180, 200, 100)},       # I
    {'main': QColor(60, 120, 200), 'light': QColor(100, 150, 220), 'dark': QColor(30, 80, 150), 'glow': QColor(60, 120, 200, 100)},      # J
    {'main': QColor(200, 130, 50), 'light': QColor(220, 160, 100), 'dark': QColor(150, 100, 30), 'glow': QColor(200, 130, 50, 100)},      # L
    {'main': QColor(200, 180, 50), 'light': QColor(220, 200, 100), 'dark': QColor(150, 130, 30), 'glow': QColor(200, 180, 50, 100)},      # O
    {'main': QColor(60, 180, 100), 'light': QColor(100, 200, 140), 'dark': QColor(30, 130, 70), 'glow': QColor(60, 180, 100, 100)},       # S
    {'main': QColor(140, 80, 180), 'light': QColor(170, 120, 200), 'dark': QColor(100, 50, 130), 'glow': QColor(140, 80, 180, 100)},      # T
    {'main': QColor(200, 70, 90), 'light': QColor(220, 110, 130), 'dark': QColor(150, 50, 70), 'glow': QColor(200, 70, 90, 100)}          # Z
]

SHAPE_COLORS = [scheme['main'] for scheme in SHAPE_COLOR_SCHEMES]

# 发光颜色（用于特效）- 降低透明度
GLOW_COLORS = [
    QColor(0, 180, 200, 60),    # I - 青色
    QColor(60, 120, 200, 60),   # J - 蓝色
    QColor(200, 130, 50, 60),   # L - 橙色
    QColor(200, 180, 50, 60),   # O - 黄色
    QColor(60, 180, 100, 60),   # S - 绿色
    QColor(140, 80, 180, 60),   # T - 紫色
    QColor(200, 70, 90, 60),    # Z - 红色
]


class Particle:
    """粒子类 - 霓虹星空效果"""
    def __init__(self, x, y, size, speed, color):
        self.x = x
        self.y = y
        self.size = size
        self.speed = speed
        self.color = color
        self.alpha = random.randint(100, 255)
        self.pulse = random.uniform(0, 2 * math.pi)
        self.trail = []  # 拖尾效果

    def update(self):
        self.y += self.speed
        self.pulse += 0.15
        self.alpha = int(150 + 100 * math.sin(self.pulse))
        if self.y > 800:
            self.y = -10
            self.x = random.randint(0, 600)
            self.trail = []


class ParticleSystem:
    """粒子系统 - 霓虹星空背景"""
    def __init__(self, width, height, count=40):
        self.width = width
        self.height = height
        self.particles = []
        for _ in range(count):
            self._create_particle(random_y=True)

    def _create_particle(self, random_y=False):
        x = random.randint(0, self.width)
        y = random.randint(0, self.height) if random_y else -10
        size = random.uniform(1.5, 4)
        speed = random.uniform(0.3, 1.0)
        # 使用偏蓝霓虹颜色
        neon_colors = [NEON_CYAN, NEON_BLUE, QColor(100, 150, 200), QColor(60, 120, 180)]
        color = random.choice(neon_colors)
        self.particles.append(Particle(x, y, size, speed, color))

    def update(self):
        for p in self.particles:
            p.update()

    def draw(self, painter):
        for p in self.particles:
            # 绘制发光效果
            for i in range(3, 0, -1):
                glow_color = QColor(p.color)
                glow_color.setAlpha(p.alpha // (i * 2))
                painter.setBrush(QBrush(glow_color))
                painter.setPen(Qt.PenStyle.NoPen)
                painter.drawEllipse(QPointF(p.x, p.y), p.size + i * 2, p.size + i * 2)

            # 绘制核心
            core_color = QColor(p.color)
            core_color.setAlpha(p.alpha)
            painter.setBrush(QBrush(core_color))
            painter.drawEllipse(QPointF(p.x, p.y), p.size, p.size)


class GlitchEffect:
    """故障效果管理器 - 赛博朋克风格"""
    def __init__(self):
        self.glitch_active = False
        self.glitch_timer = 0
        self.glitch_offset_x = 0
        self.glitch_offset_y = 0
        self.color_shift = False

    def trigger(self):
        """触发故障效果"""
        self.glitch_active = True
        self.glitch_timer = random.randint(3, 8)
        self.glitch_offset_x = random.randint(-5, 5)
        self.glitch_offset_y = random.randint(-2, 2)
        self.color_shift = random.random() > 0.5

    def update(self):
        """更新故障效果"""
        if self.glitch_active:
            self.glitch_timer -= 1
            if self.glitch_timer <= 0:
                self.glitch_active = False
                self.glitch_offset_x = 0
                self.glitch_offset_y = 0
                self.color_shift = False
            else:
                # 随机偏移
                if random.random() > 0.7:
                    self.glitch_offset_x = random.randint(-8, 8)
                    self.glitch_offset_y = random.randint(-3, 3)


class ScanlineEffect:
    """CRT扫描线效果 - 柔和版"""
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.scanline_offset = 0
        self.scanline_speed = 1  # 减慢速度

    def update(self):
        self.scanline_offset = (self.scanline_offset + self.scanline_speed) % 4

    def draw(self, painter):
        """绘制CRT扫描线效果 - 降低强度"""
        # 水平扫描线 - 更淡
        painter.setPen(QPen(QColor(0, 0, 0, 15), 1))
        for y in range(0, self.height, 4):  # 间距加大
            painter.drawLine(0, y, self.width, y)

        # 移动的扫描线（亮线）- 更淡
        scan_y = (self.scanline_offset * 30) % self.height
        gradient = QLinearGradient(0, scan_y - 15, 0, scan_y + 15)
        gradient.setColorAt(0, QColor(255, 255, 255, 0))
        gradient.setColorAt(0.5, QColor(255, 255, 255, 8))  # 降低亮度
        gradient.setColorAt(1, QColor(255, 255, 255, 0))
        painter.fillRect(0, scan_y - 15, self.width, 30, gradient)

        # 边缘暗角效果 - 更淡
        vignette = QRadialGradient(self.width / 2, self.height / 2, max(self.width, self.height) * 0.8)
        vignette.setColorAt(0.6, QColor(0, 0, 0, 0))
        vignette.setColorAt(1, QColor(0, 0, 0, 50))  # 降低暗角强度
        painter.fillRect(0, 0, self.width, self.height, vignette)


# 7-Bag 随机系统
class BagRandomizer:
    """7-Bag 随机系统，确保每7个方块包含所有7种形状"""
    def __init__(self):
        self.bag = []
        self._refill_bag()

    def _refill_bag(self):
        """填充新的7个方块"""
        self.bag = list(range(7))
        random.shuffle(self.bag)

    def next(self):
        """获取下一个方块索引"""
        if not self.bag:
            self._refill_bag()
        return self.bag.pop(0)

    def peek(self, count=3):
        """预览接下来的几个方块"""
        result = []
        temp_bag = self.bag.copy()
        for i in range(count):
            if not temp_bag:
                # 需要模拟新的bag
                new_bag = list(range(7))
                random.shuffle(new_bag)
                temp_bag.extend(new_bag)
            result.append(temp_bag.pop(0))
        return result


class SoundManager:
    """音效管理器"""
    def __init__(self):
        self.enabled = True
        self.sounds = {}
        self._load_sounds()

    def _load_sounds(self):
        sound_files = {
            'clear': 'clear.wav', 'drop': 'drop.wav', 'rotate': 'rotate.wav',
            'move': 'move.wav', 'gameover': 'gameover.wav', 'levelup': 'levelup.wav',
            'hold': 'hold.wav'
        }
        for name, filename in sound_files.items():
            sound_path = resource_path(f'sounds/{filename}')
            if os.path.exists(sound_path):
                sound = QSoundEffect()
                sound.setSource(QUrl.fromLocalFile(sound_path))
                sound.setVolume(0.5)
                self.sounds[name] = sound

    def play(self, sound_name):
        if self.enabled and sound_name in self.sounds:
            self.sounds[sound_name].play()


class Tetromino:
    """方块类"""
    def __init__(self, shape_idx=None, randomizer=None):
        if shape_idx is None:
            if randomizer:
                shape_idx = randomizer.next()
            else:
                shape_idx = random.randint(0, 6)
        self.shape_idx = shape_idx
        self.rotation = 0
        self.x = 3
        self.y = 0

    def shape(self):
        return SHAPES[self.shape_idx][self.rotation]

    def color_scheme(self):
        return SHAPE_COLOR_SCHEMES[self.shape_idx]

    def color(self):
        return SHAPE_COLORS[self.shape_idx]

    def reset_position(self):
        """重置位置和旋转"""
        self.x = 3
        self.y = 0
        self.rotation = 0


class MiniPiecePreview(QFrame):
    """小型方块预览组件 - 赛博朋克风格"""
    BLOCK_SIZE = 16

    def __init__(self, parent=None):
        super().__init__(parent)
        self.piece = None
        self.setFixedSize(80, 55)

    def set_piece(self, piece):
        self.piece = piece
        self.update()

    def paintEvent(self, event):
        super().paintEvent(event)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # 纯色深蓝黑背景
        painter.fillRect(self.rect(), DARKER_BG)

        # 简单边框
        painter.setPen(QPen(GRID_COLOR, 1))
        painter.drawRoundedRect(1, 1, self.width() - 3, self.height() - 3, 6, 6)

        if self.piece is not None:
            shape = SHAPES[self.piece][0]
            color_scheme = SHAPE_COLOR_SCHEMES[self.piece]

            shape_width = len(shape[0]) * self.BLOCK_SIZE
            shape_height = len(shape) * self.BLOCK_SIZE
            offset_x = (self.width() - shape_width) // 2
            offset_y = (self.height() - shape_height) // 2

            for row_idx, row in enumerate(shape):
                for col_idx, cell in enumerate(row):
                    if cell:
                        x = offset_x + col_idx * self.BLOCK_SIZE + 1
                        y = offset_y + row_idx * self.BLOCK_SIZE + 1
                        size = self.BLOCK_SIZE - 2

                        # 简单方块
                        painter.fillRect(x, y, size, size, color_scheme['main'])
                        painter.setPen(QPen(color_scheme['light'], 1))
                        painter.drawRect(x, y, size, size)


class HoldPiecePreview(QFrame):
    """Hold 方块预览 - 赛博朋克风格"""
    BLOCK_SIZE = 18

    def __init__(self, parent=None):
        super().__init__(parent)
        self.piece_idx = None
        self.can_hold = True
        self.setFixedSize(95, 75)

    def set_piece(self, piece_idx, can_hold=True):
        self.piece_idx = piece_idx
        self.can_hold = can_hold
        self.update()

    def paintEvent(self, event):
        super().paintEvent(event)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # 纯色深蓝黑背景
        painter.fillRect(self.rect(), DARKER_BG)

        # 简单边框
        if self.can_hold:
            painter.setPen(QPen(NEON_BLUE, 1))
        else:
            painter.setPen(QPen(GRID_COLOR, 1))
        painter.drawRoundedRect(1, 1, self.width() - 3, self.height() - 3, 7, 7)

        if self.piece_idx is not None:
            # 如果不能hold，颜色变暗
            if self.can_hold:
                color_scheme = SHAPE_COLOR_SCHEMES[self.piece_idx]
            else:
                color_scheme = {
                    'main': SHAPE_COLOR_SCHEMES[self.piece_idx]['main'].darker(150),
                    'light': SHAPE_COLOR_SCHEMES[self.piece_idx]['light'].darker(150),
                    'dark': SHAPE_COLOR_SCHEMES[self.piece_idx]['dark'].darker(150)
                }

            shape = SHAPES[self.piece_idx][0]
            shape_width = len(shape[0]) * self.BLOCK_SIZE
            shape_height = len(shape) * self.BLOCK_SIZE
            offset_x = (self.width() - shape_width) // 2
            offset_y = (self.height() - shape_height) // 2

            for row_idx, row in enumerate(shape):
                for col_idx, cell in enumerate(row):
                    if cell:
                        x = offset_x + col_idx * self.BLOCK_SIZE + 1
                        y = offset_y + row_idx * self.BLOCK_SIZE + 1
                        size = self.BLOCK_SIZE - 2

                        # 简单方块
                        painter.fillRect(x, y, size, size, color_scheme['main'])
                        painter.setPen(QPen(color_scheme['light'], 1))
                        painter.drawRect(x, y, size, size)


class Board(QFrame):
    """游戏板 - 赛博朋克风格"""
    BOARD_WIDTH = 10
    BOARD_HEIGHT = 20
    BLOCK_SIZE = 30

    def __init__(self, parent, sound_manager=None):
        super().__init__(parent)
        self.setFixedSize(
            self.BOARD_WIDTH * self.BLOCK_SIZE + 2,
            self.BOARD_HEIGHT * self.BLOCK_SIZE + 2
        )
        self.sound_manager = sound_manager
        self.randomizer = BagRandomizer()

        # 粒子系统
        self.particle_system = ParticleSystem(
            self.BOARD_WIDTH * self.BLOCK_SIZE,
            self.BOARD_HEIGHT * self.BLOCK_SIZE,
            count=35
        )

        # CRT扫描线效果
        self.scanline_effect = ScanlineEffect(
            self.BOARD_WIDTH * self.BLOCK_SIZE,
            self.BOARD_HEIGHT * self.BLOCK_SIZE
        )

        # 故障效果
        self.glitch_effect = GlitchEffect()

        # 特效计时器
        self.particle_timer = QTimer(self)
        self.particle_timer.timeout.connect(self._update_effects)
        self.particle_timer.start(33)  # ~30fps for effects

        # 消行特效
        self.clearing_lines = []
        self.clear_effect_frame = 0
        self.clear_timer = QTimer(self)
        self.clear_timer.timeout.connect(self.animate_clear)

        # 屏幕震动效果
        self.shake_offset = 0
        self.shake_decay = 0.85

        # 霓虹边框动画
        self.border_hue = 0
        self.border_pulse = 0

        # 回调函数（用于更新UI）
        self.on_hold_changed = None
        self.on_preview_changed = None

        self.init_game()

    def _update_effects(self):
        """更新所有视觉效果"""
        if not self.paused and not self.game_over:
            self.particle_system.update()
            self.scanline_effect.update()
            self.border_pulse += 0.1
            self.border_hue = (self.border_hue + 1) % 360

            # 随机触发故障效果
            if random.random() > 0.995:
                self.glitch_effect.trigger()
            self.glitch_effect.update()

        self.update()

    def init_game(self):
        """初始化游戏"""
        self.board = [[0] * self.BOARD_WIDTH for _ in range(self.BOARD_HEIGHT)]
        self.current_piece = None
        self.hold_piece = None  # 暂存的方块
        self.can_hold = True    # 是否可以使用hold
        self.randomizer = BagRandomizer()

        # 预览队列（3个）
        self.preview_pieces = []
        for _ in range(3):
            self.preview_pieces.append(Tetromino(randomizer=self.randomizer))

        self.score = 0
        self.level = 1
        self.lines_removed = 0
        self.game_over = False
        self.paused = False
        self.clearing_lines = []

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.game_loop)
        self.timer.start(self.get_speed())

        self._spawn_new_piece()

    def get_speed(self):
        base_speed = 800
        min_speed = 80
        speed_decrease = 60
        return max(min_speed, base_speed - (self.level - 1) * speed_decrease)

    def _spawn_new_piece(self):
        """从预览队列中生成新方块"""
        self.current_piece = self.preview_pieces.pop(0)
        self.current_piece.reset_position()

        # 补充预览队列
        self.preview_pieces.append(Tetromino(randomizer=self.randomizer))

        # 重置hold状态
        self.can_hold = True

        # 通知UI更新预览
        if self.on_preview_changed:
            self.on_preview_changed([p.shape_idx for p in self.preview_pieces])

        if self.on_hold_changed:
            self.on_hold_changed(self.hold_piece, self.can_hold)

        if not self.is_valid_position():
            self.game_over = True
            self.timer.stop()
            if self.sound_manager:
                self.sound_manager.play('gameover')
            self.update()

    def hold_current_piece(self):
        """Hold当前方块"""
        if not self.can_hold or self.game_over or self.paused:
            return

        if self.current_piece is None:
            return

        current_idx = self.current_piece.shape_idx

        if self.hold_piece is None:
            # 第一次hold，没有交换的方块
            self.hold_piece = current_idx
            self._spawn_new_piece()
        else:
            # 交换当前方块和hold方块
            self.hold_piece, current_idx = current_idx, self.hold_piece
            self.current_piece = Tetromino(shape_idx=current_idx)
            self.current_piece.x = 3
            self.current_piece.y = 0

        self.can_hold = False

        if self.sound_manager:
            self.sound_manager.play('hold')

        if self.on_hold_changed:
            self.on_hold_changed(self.hold_piece, self.can_hold)

        self.update()

    def is_valid_position(self, offset_x=0, offset_y=0, rotation=None):
        if self.current_piece is None:
            return False

        if rotation is None:
            shape = self.current_piece.shape()
        else:
            shape = SHAPES[self.current_piece.shape_idx][rotation]

        for row_idx, row in enumerate(shape):
            for col_idx, cell in enumerate(row):
                if cell:
                    new_x = self.current_piece.x + col_idx + offset_x
                    new_y = self.current_piece.y + row_idx + offset_y

                    if new_x < 0 or new_x >= self.BOARD_WIDTH:
                        return False
                    if new_y >= self.BOARD_HEIGHT:
                        return False

                    if new_y >= 0 and self.board[new_y][new_x]:
                        return False
        return True

    def lock_piece(self):
        shape = self.current_piece.shape()
        for row_idx, row in enumerate(shape):
            for col_idx, cell in enumerate(row):
                if cell:
                    board_x = self.current_piece.x + col_idx
                    board_y = self.current_piece.y + row_idx
                    if board_y >= 0:
                        self.board[board_y][board_x] = self.current_piece.shape_idx + 1

        if self.sound_manager:
            self.sound_manager.play('drop')

        self.check_and_clear_lines()

    def check_and_clear_lines(self):
        lines_to_clear = []
        for row in range(self.BOARD_HEIGHT):
            if all(self.board[row]):
                lines_to_clear.append(row)

        if lines_to_clear:
            self.clearing_lines = lines_to_clear
            self.clear_effect_frame = 0
            self.timer.stop()
            self.clear_timer.start(40)
        else:
            self._spawn_new_piece()

    def animate_clear(self):
        self.clear_effect_frame += 1

        # 添加震动效果
        self.shake_offset = 4

        if self.clear_effect_frame >= 10:  # 增加动画帧数
            self.clear_timer.stop()

            lines_cleared = len(self.clearing_lines)
            for row in sorted(self.clearing_lines, reverse=True):
                del self.board[row]
                self.board.insert(0, [0] * self.BOARD_WIDTH)

            self.clearing_lines = []
            self.shake_offset = 0

            # 计分
            points_table = {1: 100, 2: 300, 3: 500, 4: 800}
            self.score += points_table.get(lines_cleared, 800) * self.level
            self.lines_removed += lines_cleared

            # 升级
            new_level = self.lines_removed // 10 + 1
            if new_level > self.level:
                self.level = new_level
                if self.sound_manager:
                    self.sound_manager.play('levelup')

            if self.sound_manager:
                self.sound_manager.play('clear')

            self.timer.setInterval(self.get_speed())
            self.timer.start()
            self._spawn_new_piece()

        self.update()

    def move_left(self):
        if self.is_valid_position(offset_x=-1):
            self.current_piece.x -= 1
            if self.sound_manager:
                self.sound_manager.play('move')
            self.update()

    def move_right(self):
        if self.is_valid_position(offset_x=1):
            self.current_piece.x += 1
            if self.sound_manager:
                self.sound_manager.play('move')
            self.update()

    def move_down(self):
        if self.is_valid_position(offset_y=1):
            self.current_piece.y += 1
            self.update()
            return True
        return False

    def rotate_piece(self):
        new_rotation = (self.current_piece.rotation + 1) % 4
        if self.is_valid_position(rotation=new_rotation):
            self.current_piece.rotation = new_rotation
            if self.sound_manager:
                self.sound_manager.play('rotate')
            self.update()

    def hard_drop(self):
        drop_distance = 0
        while self.is_valid_position(offset_y=1):
            self.current_piece.y += 1
            drop_distance += 1
        self.score += drop_distance * 2
        self.lock_piece()
        self.update()

    def game_loop(self):
        if self.game_over or self.paused:
            return

        if self.is_valid_position(offset_y=1):
            self.current_piece.y += 1
        else:
            self.lock_piece()

        self.update()

    def paintEvent(self, event):
        super().paintEvent(event)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)

        # 应用故障效果偏移
        glitch_x = self.glitch_effect.glitch_offset_x
        glitch_y = self.glitch_effect.glitch_offset_y

        # 应用震动偏移
        shake_x = random.randint(-int(self.shake_offset), int(self.shake_offset)) if self.shake_offset > 0 else 0
        shake_y = random.randint(-int(self.shake_offset), int(self.shake_offset)) if self.shake_offset > 0 else 0

        total_offset_x = shake_x + glitch_x
        total_offset_y = shake_y + glitch_y

        painter.translate(total_offset_x, total_offset_y)

        # 衰减震动
        if self.shake_offset > 0:
            self.shake_offset *= self.shake_decay

        # 纯色深蓝黑背景
        painter.fillRect(self.rect(), DARKER_BG)

        # 背景网格 - 简单线条
        painter.setPen(QPen(GRID_COLOR, 1))
        for i in range(self.BOARD_WIDTH + 1):
            x = i * self.BLOCK_SIZE
            painter.drawLine(x, 0, x, self.BOARD_HEIGHT * self.BLOCK_SIZE)
        for i in range(self.BOARD_HEIGHT + 1):
            y = i * self.BLOCK_SIZE
            painter.drawLine(0, y, self.BOARD_WIDTH * self.BLOCK_SIZE, y)

        # 简单边框
        painter.setPen(QPen(NEON_BLUE, 1))
        painter.drawRect(1, 1, self.width() - 3, self.height() - 3)

        # 已锁定的方块
        for row in range(self.BOARD_HEIGHT):
            for col in range(self.BOARD_WIDTH):
                if self.board[row][col]:
                    if row in self.clearing_lines:
                        # 增强的消行特效 - 霓虹爆炸效果
                        progress = self.clear_effect_frame / 12.0
                        # 霓虹色循环
                        hue = (self.clear_effect_frame * 60 + col * 50) % 360
                        flash_color = QColor.fromHsv(hue, 255, 255)
                        flash_alpha = int(255 * (1 - progress))
                        white_flash = QColor(255, 255, 255, flash_alpha)
                        self._draw_block(painter, col, row, {'main': flash_color, 'light': white_flash, 'dark': flash_color.darker(120), 'glow': flash_color}, flash=True, flash_progress=progress)
                    else:
                        color_scheme = SHAPE_COLOR_SCHEMES[self.board[row][col] - 1]
                        self._draw_block(painter, col, row, color_scheme)

        # 当前方块和投影
        if self.current_piece and not self.game_over:
            shape = self.current_piece.shape()
            color_scheme = self.current_piece.color_scheme()

            # 投影
            ghost_y = self.current_piece.y
            while self.is_valid_position(offset_y=ghost_y - self.current_piece.y + 1):
                ghost_y += 1

            if ghost_y != self.current_piece.y:
                for row_idx, row in enumerate(shape):
                    for col_idx, cell in enumerate(row):
                        if cell:
                            x = self.current_piece.x + col_idx
                            y = ghost_y + row_idx
                            if y >= 0:
                                self._draw_ghost(painter, x, y, color_scheme)

            # 当前方块发光效果
            for row_idx, row in enumerate(shape):
                for col_idx, cell in enumerate(row):
                    if cell:
                        x = self.current_piece.x + col_idx
                        y = self.current_piece.y + row_idx
                        if y >= 0:
                            self._draw_glow(painter, x, y, color_scheme)

            # 当前方块
            for row_idx, row in enumerate(shape):
                for col_idx, cell in enumerate(row):
                    if cell:
                        x = self.current_piece.x + col_idx
                        y = self.current_piece.y + row_idx
                        if y >= 0:
                            self._draw_block(painter, x, y, color_scheme)

        # CRT扫描线效果
        self.scanline_effect.draw(painter)

        # 游戏结束
        if self.game_over:
            # 半透明深蓝黑覆盖
            painter.fillRect(self.rect(), QColor(0, 5, 15, 240))

            # 霓虹发光的 GAME OVER 文字
            painter.setFont(QFont("Microsoft YaHei", 28, QFont.Weight.Bold))

            # 多层霓虹发光效果 - 蓝色调
            glow_colors = [NEON_CYAN, NEON_BLUE, QColor(80, 120, 180)]
            for i, glow_color in enumerate(glow_colors):
                alpha = 80 - i * 25
                glow = QColor(glow_color.red(), glow_color.green(), glow_color.blue(), alpha)
                painter.setPen(glow)
                offset = (3 - i) * 2
                painter.drawText(QRect(-offset, self.height() // 2 - 70 + offset, self.width(), 50),
                               Qt.AlignmentFlag.AlignCenter, "GAME OVER")

            # 主文字 - 霓虹红
            painter.setPen(NEON_RED)
            painter.drawText(QRect(0, self.height() // 2 - 70, self.width(), 50),
                           Qt.AlignmentFlag.AlignCenter, "GAME OVER")

            # 分数 - 霓虹青色
            painter.setPen(NEON_CYAN)
            painter.setFont(QFont("Microsoft YaHei", 16))
            painter.drawText(QRect(0, self.height() // 2 - 20, self.width(), 30),
                           Qt.AlignmentFlag.AlignCenter, f"最终得分: {self.score}")

            # 统计信息 - 霓虹青色
            painter.setFont(QFont("Microsoft YaHei", 12))
            painter.setPen(NEON_CYAN)
            painter.drawText(QRect(0, self.height() // 2 + 15, self.width(), 30),
                           Qt.AlignmentFlag.AlignCenter, f"等级: {self.level}  |  消除: {self.lines_removed} 行")

            # 闪烁的重新开始提示 - 霓虹绿
            blink_alpha = int(150 + 105 * math.sin(self.border_pulse * 2))
            painter.setPen(QColor(NEON_GREEN.red(), NEON_GREEN.green(), NEON_GREEN.blue(), blink_alpha))
            painter.setFont(QFont("Microsoft YaHei", 11))
            painter.drawText(QRect(0, self.height() // 2 + 55, self.width(), 30),
                           Qt.AlignmentFlag.AlignCenter, "[ 按 R 键重新开始 ]")

        # 暂停
        if self.paused and not self.game_over:
            painter.fillRect(self.rect(), QColor(0, 5, 20, 220))

            # 霓虹发光暂停文字
            painter.setFont(QFont("Microsoft YaHei", 22, QFont.Weight.Bold))

            # 发光效果
            for i in range(3, 0, -1):
                glow = QColor(NEON_CYAN.red(), NEON_CYAN.green(), NEON_CYAN.blue(), 60 // i)
                painter.setPen(glow)
                painter.drawText(QRect(-i, i, self.width(), self.height()),
                               Qt.AlignmentFlag.AlignCenter, "游 戏 暂 停\n\n[ 按 P 继续 ]")

            painter.setPen(NEON_CYAN)
            painter.drawText(self.rect(), Qt.AlignmentFlag.AlignCenter, "游 戏 暂 停\n\n[ 按 P 继续 ]")

    def _draw_glow(self, painter, x, y, color_scheme):
        """绘制发光效果 - 简化版"""
        pass  # 不再使用发光效果

    def _draw_block(self, painter, x, y, color_scheme, flash=False, flash_progress=0):
        """绘制方块 - 简化版"""
        rect_x = x * self.BLOCK_SIZE + 1
        rect_y = y * self.BLOCK_SIZE + 1
        size = self.BLOCK_SIZE - 2

        if flash:
            # 简单闪光效果
            alpha = int(255 * (1 - flash_progress))
            flash_color = QColor(color_scheme['main'])
            flash_color.setAlpha(alpha)
            painter.fillRect(rect_x, rect_y, size, size, flash_color)
            painter.setPen(QPen(QColor(255, 255, 255, alpha), 1))
            painter.drawRect(rect_x, rect_y, size - 1, size - 1)
            return

        # 简单纯色方块
        painter.fillRect(rect_x, rect_y, size, size, color_scheme['main'])
        painter.setPen(QPen(color_scheme['light'], 1))
        painter.drawRect(rect_x, rect_y, size - 1, size - 1)

    def _draw_ghost(self, painter, x, y, color_scheme):
        """绘制霓虹投影效果"""
        rect_x = x * self.BLOCK_SIZE + 1
        rect_y = y * self.BLOCK_SIZE + 1
        size = self.BLOCK_SIZE - 2

        # 创建圆角矩形
        path = QPainterPath()
        radius = 5
        path.addRoundedRect(QRectF(rect_x, rect_y, size, size), radius, radius)

        # 半透明填充
        ghost_color = QColor(color_scheme['main'])
        ghost_color.setAlpha(25)
        painter.fillPath(path, QBrush(ghost_color))

        # 霓虹虚线边框
        glow_pen = QColor(color_scheme['main'])
        glow_pen.setAlpha(80)
        painter.setPen(QPen(glow_pen, 2, Qt.PenStyle.DashLine))
        painter.drawPath(path)


class TetrisGame(QMainWindow):
    """主窗口 - 赛博朋克风格"""
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TETRIS // 俄罗斯方块")
        self.setFixedSize(640, 720)

        # 纯色深色背景
        self.setStyleSheet("""
            QMainWindow {
                background: #080c14;
            }
        """)

        self.sound_manager = SoundManager()

        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        layout = QHBoxLayout(main_widget)
        layout.setContentsMargins(15, 10, 15, 10)
        layout.setSpacing(15)

        # ===== 左侧：Hold 区域 =====
        left_panel = QWidget()
        left_panel.setFixedWidth(100)
        left_layout = QVBoxLayout(left_panel)
        left_layout.setSpacing(8)

        # HOLD 标题
        hold_title = QLabel("HOLD")
        hold_title.setStyleSheet("""
            QLabel {
                color: #4488aa;
                font-size: 14px;
                font-weight: bold;
                padding: 5px;
                text-transform: uppercase;
                letter-spacing: 2px;
            }
        """)
        hold_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        left_layout.addWidget(hold_title)

        self.hold_preview = HoldPiecePreview()
        left_layout.addWidget(self.hold_preview, alignment=Qt.AlignmentFlag.AlignCenter)

        left_layout.addStretch()

        # Hold 操作提示
        hold_hint = QLabel("[ C / Shift ]")
        hold_hint.setStyleSheet("""
            QLabel {
                color: #445566;
                font-size: 10px;
                padding: 3px;
            }
        """)
        hold_hint.setAlignment(Qt.AlignmentFlag.AlignCenter)
        left_layout.addWidget(hold_hint)

        layout.addWidget(left_panel)

        # ===== 中间：游戏板 =====
        center_widget = QWidget()
        center_layout = QVBoxLayout(center_widget)
        center_layout.setContentsMargins(0, 0, 0, 0)

        self.board = Board(self, self.sound_manager)
        self.board.on_hold_changed = self._update_hold
        self.board.on_preview_changed = self._update_preview
        center_layout.addWidget(self.board, alignment=Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(center_widget)

        # ===== 右侧：信息面板 =====
        right_panel = QWidget()
        right_panel.setFixedWidth(155)
        right_layout = QVBoxLayout(right_panel)
        right_layout.setSpacing(10)

        # 标题 - 简单样式
        title = QLabel("TETRIS")
        title.setStyleSheet("""
            QLabel {
                color: #4488aa;
                font-size: 24px;
                font-weight: bold;
                padding: 8px;
                letter-spacing: 4px;
            }
        """)
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        right_layout.addWidget(title)

        # 分数信息 - 简单卡片
        info_frame = QFrame()
        info_frame.setStyleSheet("""
            QFrame {
                background: #0a0e18;
                border: 1px solid #1a2a3a;
                border-radius: 8px;
            }
        """)
        info_layout = QVBoxLayout(info_frame)
        info_layout.setSpacing(8)
        info_layout.setContentsMargins(12, 10, 12, 10)

        self._add_info_row(info_layout, "SCORE", "score_value", "#4488aa", "28px")
        self._add_info_row(info_layout, "LEVEL", "level_value", "#88aa44", "28px")
        self._add_info_row(info_layout, "LINES", "lines_value", "#44aa88", "28px")

        right_layout.addWidget(info_frame)

        # NEXT 预览标题
        next_title = QLabel("NEXT")
        next_title.setStyleSheet("""
            QLabel {
                color: #4488aa;
                font-size: 14px;
                font-weight: bold;
                padding: 5px;
                letter-spacing: 2px;
            }
        """)
        right_layout.addWidget(next_title)

        self.preview_widgets = []
        for i in range(3):
            preview = MiniPiecePreview()
            self.preview_widgets.append(preview)
            right_layout.addWidget(preview, alignment=Qt.AlignmentFlag.AlignCenter)

        right_layout.addStretch()

        # 控制说明 - 赛博朋克风格
        controls = QLabel(
            "[ ← → ] 移动\n"
            "[  ↑  ] 旋转\n"
            "[  ↓  ] 软降\n"
            "[SPACE] 硬降\n"
            "[  C  ] 暂存\n"
            "[  P  ] 暂停\n"
            "[  R  ] 重开\n"
            "[  M  ] 静音"
        )
        controls.setStyleSheet("""
            QLabel {
                color: #445566;
                font-size: 10px;
                line-height: 1.6;
                padding: 5px;
                font-family: monospace;
            }
        """)
        right_layout.addWidget(controls)

        # 音效状态
        self.sound_status = QLabel("[ SOUND: ON ]")
        self.sound_status.setStyleSheet("""
            QLabel {
                color: #44aa66;
                font-size: 10px;
                font-family: monospace;
                padding: 3px;
            }
        """)
        self.sound_status.setAlignment(Qt.AlignmentFlag.AlignCenter)
        right_layout.addWidget(self.sound_status)

        layout.addWidget(right_panel)

        # 更新计时器
        self.update_timer = QTimer(self)
        self.update_timer.timeout.connect(self.update_info)
        self.update_timer.start(50)

    def _add_info_row(self, layout, label_text, attr_name, color, font_size):
        label = QLabel(label_text)
        label.setStyleSheet("""
            QLabel {
                color: #445566;
                font-size: 11px;
                letter-spacing: 1px;
            }
        """)
        layout.addWidget(label)

        value = QLabel("0")
        value.setStyleSheet(f"""
            QLabel {{
                color: {color};
                font-size: {font_size};
                font-weight: bold;
                font-family: monospace;
            }}
        """)
        layout.addWidget(value)

        setattr(self, attr_name, value)

    def _update_hold(self, piece_idx, can_hold):
        """更新 Hold 显示"""
        self.hold_preview.set_piece(piece_idx, can_hold)

    def _update_preview(self, piece_indices):
        """更新预览显示"""
        for i, preview_widget in enumerate(self.preview_widgets):
            if i < len(piece_indices):
                preview_widget.set_piece(piece_indices[i])
            else:
                preview_widget.set_piece(None)

    def update_info(self):
        self.score_value.setText(str(self.board.score))
        self.level_value.setText(str(self.board.level))
        self.lines_value.setText(str(self.board.lines_removed))

    def keyPressEvent(self, event):
        key = event.key()

        if key == Qt.Key.Key_P:
            self.board.paused = not self.board.paused
            self.board.update()
        elif key == Qt.Key.Key_R:
            self.board.init_game()
            self.hold_preview.set_piece(None, True)
            self.update_info()
        elif key == Qt.Key.Key_M:
            self.sound_manager.enabled = not self.sound_manager.enabled
            self.sound_status.setText("[ SOUND: ON ]" if self.sound_manager.enabled else "[ SOUND: OFF ]")
            self.sound_status.setStyleSheet("""
                QLabel {
                    color: #44aa66;
                    font-size: 10px;
                    font-family: monospace;
                    padding: 3px;
                }
            """ if self.sound_manager.enabled else """
                QLabel {
                    color: #aa6644;
                    font-size: 10px;
                    font-family: monospace;
                    padding: 3px;
                }
            """)
        elif not self.board.game_over and not self.board.paused:
            if key == Qt.Key.Key_Left:
                self.board.move_left()
            elif key == Qt.Key.Key_Right:
                self.board.move_right()
            elif key == Qt.Key.Key_Down:
                self.board.move_down()
            elif key == Qt.Key.Key_Up:
                self.board.rotate_piece()
            elif key == Qt.Key.Key_Space:
                self.board.hard_drop()
            elif key in (Qt.Key.Key_C, Qt.Key.Key_Shift):
                self.board.hold_current_piece()

    def closeEvent(self, event):
        self.board.timer.stop()
        self.update_timer.stop()
        event.accept()


def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    font = QFont("Microsoft YaHei", 10)
    app.setFont(font)
    game = TetrisGame()
    game.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
