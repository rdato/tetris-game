@echo off
chcp 65001 >nul 2>&1
echo ========================================
echo   俄罗斯方块游戏 - 打包脚本
echo ========================================
echo.

REM 检查虚拟环境
if not exist "venv" (
    echo [1/5] 创建虚拟环境...
    python -m venv venv
    if errorlevel 1 (
        echo [错误] 创建虚拟环境失败
        pause
        exit /b 1
    )
) else (
    echo [1/5] 虚拟环境已存在
)

REM 激活虚拟环境
echo [2/5] 激活虚拟环境...
call venv\Scripts\activate.bat

REM 升级 pip
echo [3/5] 升级 pip...
python -m pip install --upgrade pip -q

REM 安装依赖
echo [4/5] 安装依赖 (PyQt6, PyInstaller)...
pip install PyQt6 PyInstaller -q
if errorlevel 1 (
    echo [错误] 安装依赖失败
    pause
    exit /b 1
)

REM 清理旧的打包文件
if exist "build" rmdir /s /q "build" >nul 2>&1
if exist "dist" rmdir /s /q "dist" >nul 2>&1

REM 开始打包
echo [5/5] 开始打包...
echo.

pyinstaller --clean ^
    --name "Tetris" ^
    --windowed ^
    --onefile ^
    --add-data "sounds;sounds" ^
    --hidden-import PyQt6.QtCore ^
    --hidden-import PyQt6.QtGui ^
    --hidden-import PyQt6.QtWidgets ^
    --hidden-import PyQt6.QtMultimedia ^
    --collect-all PyQt6 ^
    tetris.py

if errorlevel 1 (
    echo.
    echo ========================================
    echo   打包失败，请检查错误信息
    echo ========================================
) else (
    echo.
    echo ========================================
    echo   打包成功！
    echo ========================================
    echo.
    echo   可执行文件位置: dist\Tetris.exe
    echo.
    echo   你可以将此 .exe 文件发送给朋友游玩
    echo.
)

call deactivate
pause
