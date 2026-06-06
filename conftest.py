"""
Pytest 全局配置 — 浏览器驱动管理

fixture (夹具) 是 Pytest 的核心概念：
它定义了测试用例运行前/后的准备工作，比如启动浏览器、登录、清理数据等。
测试用例通过参数接收 fixture 的返回值。
"""

import pytest
import os
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


def _create_chrome_options():
    """创建 Chrome 浏览器配置"""
    options = webdriver.ChromeOptions()
    # 最常见的反反爬设置：禁用自动化检测标志
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationSwitches", False)
    # 窗口大小（保证元素可见）
    options.add_argument("--window-size=1920,1080")
    return options


@pytest.fixture(scope="function", name="driver")
def driver_fixture():
    """
    浏览器驱动夹具

    每个测试用例自动分配一个全新的浏览器实例，
    用例结束后自动关闭浏览器，互不干扰。

    用法：测试函数参数里直接写 `def test_xxx(driver):`
    """
    options = _create_chrome_options()

    # webdriver-manager 自动检测 Chrome 版本并下载匹配的驱动
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    driver.implicitly_wait(10)  # 隐式等待：找不到元素时最多等10秒
    yield driver               # yield = 把 driver 交给测试用例

    # 测试用例执行完毕后，关闭浏览器
    driver.quit()


@pytest.fixture(scope="function", name="base_url")
def base_url_fixture():
    """测试目标网址"""
    return "https://www.baidu.com"


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    测试失败时自动截图

    这是 Pytest 的钩子函数（hook），
    在每个测试用例执行完成后自动调用。
    如果用例失败（call.excinfo 不是 None），自动截取浏览器画面。
    """
    outcome = yield
    report = outcome.get_result()

    # 只在测试执行阶段失败时才截图
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver is not None:
            # 确保截图目录存在
            screenshot_dir = os.path.join(os.path.dirname(__file__), "screenshots")
            os.makedirs(screenshot_dir, exist_ok=True)

            # 用测试用例名+时间戳命名截图
            filename = f"{item.name}_{int(time.time())}.png"
            filepath = os.path.join(screenshot_dir, filename)
            driver.save_screenshot(filepath)
            print(f"\n📸 失败截图已保存: {filepath}")
