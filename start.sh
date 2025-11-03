#!/bin/bash

echo "========================================"
echo "   电子书阅读系统 - 启动脚本"
echo "========================================"
echo

# 检查Node.js是否安装
if ! command -v node &> /dev/null; then
    echo "错误: 未检测到Node.js，请先安装Node.js"
    echo "下载地址: https://nodejs.org/"
    read -p "按任意键退出..."
    exit 1
fi

echo "检测到Node.js版本:"
node --version
echo

# 检查后端是否运行
echo "检查后端服务..."
if ! curl -s http://localhost:8000/api/books/ > /dev/null; then
    echo "警告: 后端服务未运行，请先启动后端服务"
    echo "后端启动命令: cd backend && python manage.py runserver"
    echo
fi

# 安装前端依赖
echo "安装前端依赖..."
echo

echo "安装后台管理系统依赖..."
cd frontend/admin
if [ -d "node_modules" ]; then
    echo "依赖已存在，跳过安装"
else
    npm install
    if [ $? -ne 0 ]; then
        echo "错误: 依赖安装失败"
        read -p "按任意键退出..."
        exit 1
    fi
fi

echo
echo "安装读者网站依赖..."
cd ../reader
if [ -d "node_modules" ]; then
    echo "依赖已存在，跳过安装"
else
    npm install
    if [ $? -ne 0 ]; then
        echo "错误: 依赖安装失败"
        read -p "按任意键退出..."
        exit 1
    fi
fi

echo
echo "依赖安装完成！"
echo

# 启动前端服务
echo "启动前端服务..."
echo

echo "启动后台管理系统 (端口: 3000)..."
cd ../admin
npm run dev &

sleep 2

echo "启动读者网站 (端口: 3001)..."
cd ../reader
npm run dev &

echo
echo "========================================"
echo "   服务启动成功！"
echo "========================================"
echo
echo "访问地址:"
echo "   后台管理系统: http://localhost:3000"
echo "   读者网站: http://localhost:3001"
echo "   后端API: http://localhost:8000"
echo
echo "按Ctrl+C停止所有服务"

# 等待用户中断
wait