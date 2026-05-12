# TradeMediaRSS Windows 启动脚本

Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "TradeMediaRSS - 启动向导" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

# 检查 Python
Write-Host "[1/4] 检查 Python 环境..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "  ✓ Python 已安装：$pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "  ✗ Python 未安装，请先安装 Python 3.8+" -ForegroundColor Red
    exit 1
}

# 安装依赖
Write-Host ""
Write-Host "[2/4] 安装 Python 依赖..." -ForegroundColor Yellow
Set-Location "$PSScriptRoot\TradeMediaRSS"
pip install -r requirements.txt
Write-Host "  ✓ 依赖安装完成" -ForegroundColor Green

# 启动后端
Write-Host ""
Write-Host "[3/4] 启动后端 API 服务..." -ForegroundColor Yellow
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PSScriptRoot\TradeMediaRSS'; python api_server.py"
Write-Host "  ✓ 后端服务已启动 (端口 4000)" -ForegroundColor Green

# 启动前端
Write-Host ""
Write-Host "[4/4] 启动前端 Web 服务..." -ForegroundColor Yellow
Set-Location "$PSScriptRoot\web"

if (!(Test-Path "node_modules")) {
    Write-Host "  首次运行，正在安装 npm 依赖..." -ForegroundColor Yellow
    npm install
}

npm run dev
Write-Host "  ✓ 前端服务已启动 (端口 3000)" -ForegroundColor Green

Write-Host ""
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "启动完成！" -ForegroundColor Green
Write-Host "后端：http://localhost:4000" -ForegroundColor White
Write-Host "前端：http://localhost:3000" -ForegroundColor White
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "按 Ctrl+C 停止前端服务" -ForegroundColor Yellow
Write-Host "关闭 PowerShell 窗口停止后端服务" -ForegroundColor Yellow