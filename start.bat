@echo off
echo ========================================
echo   电子书阅读系统 - 启动脚本
echo ========================================
echo.

REM 检查Node.js是否安装
node --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未检测到Node.js，请先安装Node.js
    echo 下载地址: https://nodejs.org/
    pause
    exit /b 1
)

echo 检测到Node.js版本:
node --version
echo.

REM 检查后端是否运行
echo 检查后端服务...
curl -s http://localhost:8000/api/books/ >nul 2>&1
if errorlevel 1 (
    echo 警告: 后端服务未运行，请先启动后端服务
    echo 后端启动命令: cd backend && python manage.py runserver
    echo.
)

REM 安装前端依赖
echo 安装前端依赖...
echo.

echo 安装后台管理系统依赖...
cd frontend\admin
if exist node_modules (
    echo 依赖已存在，跳过安装
) else (
    npm install
    if errorlevel 1 (
        echo 错误: 依赖安装失败
        pause
        exit /b 1
    )
)

echo.
echo 安装读者网站依赖...
cd ..\reader
if exist node_modules (
    echo 依赖已存在，跳过安装
) else (
    npm install
    if errorlevel 1 (
        echo 错误: 依赖安装失败
        pause
        exit /b 1
    )
)

echo.
echo 依赖安装完成！
echo.

REM 启动前端服务
echo 启动前端服务...
echo.

echo 启动后台管理系统 (端口: 3000)...
start "后台管理系统" cmd /k "cd frontend\admin && npm run dev"

echo 启动读者网站 (端口: 3001)...
start "读者网站" cmd /k "cd frontend\reader && npm run dev"

echo.
echo ========================================
echo   服务启动成功！
echo ========================================
echo.
echo 访问地址:
echo   后台管理系统: http://localhost:3000
echo   读者网站: http://localhost:3001
echo   后端API: http://localhost:8000
echo.
echo 按任意键退出...
pause