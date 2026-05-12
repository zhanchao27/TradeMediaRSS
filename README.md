# TradeMediaRSS 快速开始指南

## Windows 环境快速启动

### 方法一：一键启动脚本（推荐）

双击运行 `start.ps1` 或在 PowerShell 中执行：

```powershell
cd D:\Trae_info_collection_app\TradeMediaRSS
.\start.ps1
```

### 方法二：手动启动

#### 1. 安装依赖

```powershell
# 后端依赖
cd D:\Trae_info_collection_app\TradeMediaRSS\TradeMediaRSS
pip install -r requirements.txt

# 前端依赖
cd D:\Trae_info_collection_app\TradeMediaRSS\web
npm install
```

#### 2. 启动后端服务

新开一个 PowerShell 窗口：

```powershell
cd D:\Trae_info_collection_app\TradeMediaRSS\TradeMediaRSS
python api_server.py
```

#### 3. 启动前端服务

再新开一个 PowerShell 窗口：

```powershell
cd D:\Trae_info_collection_app\TradeMediaRSS\web
npm run dev
```

#### 4. 访问页面

浏览器访问：http://localhost:3000

---

## 功能说明

### 后端功能
- ✅ RSS 自动抓取（4 个食品饮料媒体源）
- ✅ 文章正文提取（前 5 篇演示）
- ✅ RESTful API 接口
- ✅ CORS 跨域支持
- ✅ SQLite 数据存储

### 前端功能
- ✅ 轮播 Banner（展示最新 5 篇文章）
- ✅ 导航栏分类（细分行业 / 媒体 / 最新热点）
- ✅ 文章卡片展示
- ✅ 点击跳转原文
- ✅ 响应式设计

---

## 技术栈

**后端**
- Python 3.8+
- Flask (Web 框架)
- Flask-CORS (跨域支持)
- feedparser (RSS 解析)
- BeautifulSoup4 (HTML 解析)

**前端**
- Vue 3
- Vite
- Vue Router
- Axios

---

## 常见问题

### 1. Python 依赖安装失败

```powershell
# 使用国内镜像源
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 2. 端口被占用

修改 `api_server.py` 中的端口号（默认 4000）

### 3. 前端页面空白

- 检查后端服务是否启动
- 浏览器访问 http://localhost:4000/health 测试 API
- 清除浏览器缓存

---

## 项目结构

```
TradeMediaRSS/
├── TradeMediaRSS/          # 后端代码
│   ├── api_server.py       # Flask API 服务
│   ├── run_fetch.py        # 抓取脚本
│   ├── src/
│   │   ├── config.py       # 配置文件
│   │   ├── rss_fetcher.py  # RSS 抓取模块
│   │   └── article_extractor.py  # 文章提取模块
│   ├── data/               # 数据存储目录
│   └── requirements.txt    # Python 依赖
├── web/                    # 前端代码
│   ├── src/
│   │   ├── components/     # Vue 组件
│   │   ├── views/          # 页面视图
│   │   ├── api/            # API 服务
│   │   └── router/         # 路由配置
│   ├── package.json        # npm 配置
│   └── vite.config.js      # Vite 配置
└── start.ps1               # Windows 启动脚本
```

---

## 开发说明

### 抓取新文章

```powershell
cd D:\Trae_info_collection_app\TradeMediaRSS\TradeMediaRSS
python run_fetch.py
```

### 添加新的 RSS 源

编辑 `TradeMediaRSS/src/config.py`，在 `RSS_FEEDS` 数组中添加新的 RSS 地址。

---

## Windows 适配说明

本项目已完全适配 Windows 环境：
- ✅ 路径分隔符自动处理（使用 os.path.join）
- ✅ PowerShell 启动脚本
- ✅ Windows 友好的文件操作
- ✅ 跨平台兼容性设计