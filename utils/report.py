"""
测试辅助工具：截图、等待、日志
"""

import os
import time


def take_screenshot(driver, test_name, save_dir="screenshots"):
    """
    保存当前浏览器画面截图

    参数:
        driver: WebDriver 实例
        test_name: 测试用例名称
        save_dir: 截图保存目录
    """
    os.makedirs(save_dir, exist_ok=True)
    filename = f"{test_name}_{int(time.time())}.png"
    filepath = os.path.join(save_dir, filename)
    driver.save_screenshot(filepath)
    print(f"[Screenshot] Saved: {filepath}")
    return filepath


def highlight_element(driver, element):
    """
    高亮某个元素（红色边框闪烁），方便调试时看清操作了哪个元素

    参数:
        driver: WebDriver 实例
        element: 要高亮的元素对象（WebElement）
    """
    original_style = element.get_attribute("style")
    # 给元素加红色粗边框
    driver.execute_script(
        "arguments[0].style.border='3px solid red';", element
    )
    time.sleep(0.5)
    # 恢复原样
    driver.execute_script(
        f"arguments[0].style='{original_style}';", element
    )
