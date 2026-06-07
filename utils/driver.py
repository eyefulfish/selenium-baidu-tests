"""
浏览器驱动管理工具（Edge 浏览器，Chromium 内核）

提供 driver 创建和常用操作封装
"""

from selenium import webdriver
from selenium.webdriver.edge.service import Service
from webdriver_manager.microsoft import EdgeChromiumDriverManager


def create_driver(headless=False):
    """
    创建 Edge 浏览器驱动实例

    参数:
        headless: True = 无头模式（不显示浏览器窗口，适合服务器/CI环境）

    返回:
        webdriver.Edge 实例
    """
    options = webdriver.EdgeOptions()
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])

    if headless:
        options.add_argument("--headless=new")     # 新版无头模式
        options.add_argument("--window-size=1920,1080")

    service = Service(EdgeChromiumDriverManager().install())
    driver = webdriver.Edge(service=service, options=options)
    driver.implicitly_wait(10)
    return driver
