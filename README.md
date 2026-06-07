# 🧪 Selenium 百度自动化测试实战

基于 **Python + Selenium WebDriver + Pytest** 的 Web 自动化测试项目，以百度搜索和登录功能为测试对象。

🎯 软件测试实习生求职作品 | 面试展示项目

---

## ✨ 项目亮点

- ✅ 使用 **Selenium WebDriver 4.x** 实现浏览器自动化操作
- ✅ 使用 **Pytest** 测试框架组织用例，结构清晰
- ✅ **数据驱动测试**：从 JSON 文件读取关键词，一份代码测多种数据
- ✅ 自动生成 **HTML 测试报告**（pytest-html），结果一目了然
- ✅ 测试失败时**自动截图**，方便排查问题
- ✅ 演示 **5 种 Selenium 元素定位策略**（ID / Name / XPath / CSS Selector / Class Name）
- ✅ 使用 **webdriver-manager** 自动管理浏览器驱动，无需手动配置
- ✅ **智能适配百度页面改版**：自动识别新旧版搜索框，防止测试因页面变化而崩溃
- ✅ 同时支持 **Chrome** 和 **Edge** 浏览器（Chromium 内核）

---

## 📁 项目结构

```
selenium-baidu-tests/
├── conftest.py                # Pytest 全局配置（浏览器启动/关闭/失败截图）
├── test_baidu_search.py       # 百度搜索测试用例
├── test_baidu_login.py        # 百度登录测试用例
├── test_data/
│   └── keywords.json          # 搜索关键词数据（数据驱动用）
├── utils/
│   ├── __init__.py
│   ├── driver.py              # 浏览器驱动管理工具
│   └── report.py              # 截图和调试辅助工具
├── reports/                   # 测试报告输出目录
├── screenshots/               # 失败截图输出目录
├── requirements.txt           # Python 依赖列表
└── README.md
```

---

## 🚀 快速开始

### 1. 环境要求

- Python 3.8+
- Chrome 或 Edge 浏览器（Chromium 内核）
- Git

### 2. 克隆项目

```bash
git clone https://github.com/你的用户名/selenium-baidu-tests.git
cd selenium-baidu-tests
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 运行测试

```bash
# 运行所有测试用例（会在浏览器中看到自动化操作）
pytest -v

# 运行搜索相关用例
pytest test_baidu_search.py -v

# 运行登录相关用例
pytest test_baidu_login.py -v

# 生成 HTML 测试报告
pytest --html=reports/report.html --self-contained-html

# 运行后打开 reports/report.html 查看报告
```

---

## 📊 测试覆盖

### 百度搜索
| 用例编号 | 测试场景 | 验证点 |
|---------|---------|--------|
| TC-S01 | 单个关键词搜索 | 结果页标题包含关键词 |
| TC-S02 | 回车键触发搜索 | 按回车后页面正确跳转 |
| TC-S03 | 搜索结果不为空 | 至少返回指定数量结果 |
| TC-S04 | 搜索框清空 | 清空后输入框为空 |
| TC-S05 | 数据驱动多关键词 | 5个不同关键词逐一搜索验证 |

### 百度登录
| 用例编号 | 测试场景 | 验证点 |
|---------|---------|--------|
| TC-L01 | 从首页进入登录页 | 点击登录后 URL 正确跳转 |
| TC-L02 | 空密码登录（负面测试） | 应有错误提示 |
| TC-L03 | 登录页元素定位 | 5种定位策略演示 |

---

## 🛠 技术栈

| 技术 | 用途 |
|------|------|
| **Selenium WebDriver 4.x** | 浏览器自动化核心库 |
| **Pytest** | Python 测试框架 |
| **pytest-html** | HTML 测试报告生成 |
| **webdriver-manager** | 浏览器驱动自动下载管理 |
| **Edge / Chrome** | Chromium 内核浏览器驱动 |

---

## 📝 作者

- **陆飞宏** - 广东理工学院 软件工程 大三
- 求职意向：软件测试实习生 / 测试开发实习生（深圳）
- 技术栈：Python · Selenium · Pytest · Edge/Chrome · SQL · Postman · Linux

---

## 📄 许可证

MIT License — 欢迎参考学习！
