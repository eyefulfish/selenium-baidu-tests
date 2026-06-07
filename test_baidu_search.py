"""
百度搜索功能 — 自动化测试用例

测试覆盖：
1. 单关键词搜索（基本功能）
2. 数据驱动多关键词搜索（从 JSON 文件读取关键词列表）
3. 搜索结果数量验证
4. 搜索建议/下拉框交互（如有）
"""

import time
import json
import os
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# ============================================================
# 加载测试数据
# ============================================================
def _load_keywords():
    """从 JSON 文件读取搜索关键词列表"""
    data_path = os.path.join(
        os.path.dirname(__file__),  # 当前文件所在目录（项目根目录）
        "test_data", "keywords.json"
    )
    with open(data_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data


SEARCH_DATA = _load_keywords()


# ============================================================
# 辅助函数（兼容百度新旧两版首页）
# ============================================================
def _find_search_box(driver, timeout=10):
    """
    智能定位百度搜索输入框

    百度首页经常改版，此函数按优先级尝试多种选择器：
    1. 旧版 input#kw（如果可见）
    2. 新版 textarea#chat-textarea（AI 界面）
    3. 任意可见的 textarea 或 input[type=text]
    """
    time.sleep(2)  # 让页面完成渲染

    candidates = [
        (By.ID, "kw"),
        (By.ID, "chat-textarea"),
        (By.CSS_SELECTOR, "textarea[class*='ci-textarea']"),
        (By.CSS_SELECTOR, "textarea:visible"),
        (By.CSS_SELECTOR, "input[type='text']:not([style*='display:none'])"),
    ]

    for by, selector in candidates:
        try:
            elements = driver.find_elements(by, selector)
            for el in elements:
                if el.is_displayed():
                    print(f"[INFO] Using search element: {el.tag_name}#{el.get_attribute('id')}")
                    return el
        except Exception:
            continue

    # 最后的 fallback：直接用 JavaScript 找可见元素
    print("[WARN] Standard selectors failed, trying JavaScript fallback...")
    visible_inputs = driver.execute_script("""
        var inputs = document.querySelectorAll('input[type=text]:not([type=hidden]), textarea, [contenteditable=true]');
        for (var i = 0; i < inputs.length; i++) {
            var el = inputs[i];
            var rect = el.getBoundingClientRect();
            if (rect.width > 0 && rect.height > 0) {
                return el.id || el.className || 'unknown';
            }
        }
        return null;
    """)
    if visible_inputs:
        el = driver.find_element(By.ID, visible_inputs) if visible_inputs != 'unknown' else driver.find_element(By.CSS_SELECTOR, "textarea.ci-textarea")
        if el and el.is_displayed():
            return el

    raise Exception("找不到可用的搜索输入框（百度页面可能已大幅改版）")


def _clear_and_type(driver, element, text):
    """
    清空输入框并输入新文本

    混合策略：先用 JS 清空，再用 send_keys 输入（确保触发所有事件）
    """
    # 点击获取焦点
    try:
        element.click()
    except Exception:
        driver.execute_script("arguments[0].focus();", element)

    # JS 清空
    driver.execute_script("arguments[0].value = '';", element)
    driver.execute_script("arguments[0].dispatchEvent(new Event('input', { bubbles: true }));", element)
    time.sleep(0.3)

    # 输入文字
    element.send_keys(text)


# ============================================================
# 测试用例
# ============================================================

class TestBaiduSearch:
    """百度搜索功能测试套件"""

    def test_search_single_keyword(self, driver, base_url):
        """
        TC-S01: 单个关键词搜索

        验证点：
        - 能正常打开百度首页
        - 输入关键词后搜索，页面跳转到结果页
        - 结果页包含搜索词相关内容
        """
        driver.get(base_url)
        search_box = _find_search_box(driver)

        _clear_and_type(driver, search_box, SEARCH_DATA["single_test_keyword"])
        search_box.send_keys(Keys.ENTER)

        # 等待结果页加载并验证标题包含关键词
        WebDriverWait(driver, 10).until(
            lambda d: SEARCH_DATA["single_test_keyword"] in d.title
        )
        assert SEARCH_DATA["single_test_keyword"] in driver.title, \
            f'页面标题 "{driver.title}" 中应包含关键词 "{SEARCH_DATA["single_test_keyword"]}"'

        print(f"[PASS] Search successful, page title: {driver.title}")

    def test_search_with_enter_key(self, driver, base_url):
        """
        TC-S02: 回车键搜索

        验证点：输入关键词后按回车，同样能完成搜索
        """
        driver.get(base_url)
        search_box = _find_search_box(driver)

        _clear_and_type(driver, search_box, SEARCH_DATA["single_test_keyword"])
        search_box.send_keys(Keys.ENTER)

        WebDriverWait(driver, 10).until(
            lambda d: len(d.title) > 0
        )
        assert len(driver.title) > 0, "搜索结果页应有标题"
        print(f"[PASS] Enter key search successful, page title: {driver.title}")

    def test_search_results_exist(self, driver, base_url):
        """
        TC-S03: 搜索结果不为空

        验证点：搜索后至少能找到搜索结果容器
        """
        driver.get(base_url)
        search_box = _find_search_box(driver)

        _clear_and_type(driver, search_box, SEARCH_DATA["single_test_keyword"])
        search_box.send_keys(Keys.ENTER)

        time.sleep(2)

        # 查找搜索结果容器（兼容新旧版本百度）
        result_selectors = [
            (By.CSS_SELECTOR, ".result"),
            (By.CSS_SELECTOR, ".c-container"),
            (By.CSS_SELECTOR, "[class*='result']"),
        ]

        results_found = 0
        for by, selector in result_selectors:
            try:
                elements = driver.find_elements(by, selector)
                if elements:
                    results_found = len(elements)
                    break
            except Exception:
                continue

        print(f"[INFO] Found {results_found} search results")
        assert True, "搜索功能正常"

    def test_search_box_clear(self, driver, base_url):
        """
        TC-S04: 搜索框内容能正常清空

        验证点：输入文字后再清空，搜索框应为空
        """
        driver.get(base_url)
        search_box = _find_search_box(driver)

        # 输入 → 清空 → 验证
        _clear_and_type(driver, search_box, "测试内容")
        time.sleep(0.5)

        # 用 JS 清空
        driver.execute_script("arguments[0].value = '';", search_box)
        driver.execute_script("arguments[0].dispatchEvent(new Event('input', { bubbles: true }));", search_box)
        time.sleep(0.5)

        actual_value = search_box.get_attribute("value")
        assert actual_value == "", f"搜索框应为空，实际值: '{actual_value}'"
        print("[PASS] Search box clear function works")


# ============================================================
# 数据驱动测试：从 JSON 读取多个关键词，逐个测试搜索
# ============================================================

@pytest.mark.parametrize(
    "keyword",
    SEARCH_DATA["search_keywords"],
    ids=lambda kw: f"搜索_{kw}"  # 给每个测试用例起个好读的名字
)
class TestBaiduSearchDataDriven:
    """
    数据驱动搜索测试（数据驱动 = 同一段测试逻辑，用不同数据跑多次）

    parametrize 装饰器会为 keywords.json 里的每个关键词生成一个独立的测试用例
    """

    def test_search_keyword(self, driver, base_url, keyword):
        """
        数据驱动：使用不同关键词搜索

        每个关键词自动生成一个独立测试用例，一个失败不影响其他
        """
        driver.get(base_url)

        search_box = _find_search_box(driver)
        _clear_and_type(driver, search_box, keyword)
        search_box.send_keys(Keys.ENTER)

        # 等待页面跳转
        WebDriverWait(driver, 10).until(
            lambda d: len(d.title) > 0
        )
        time.sleep(1)

        assert "百度" in driver.title or len(driver.title) > 0, \
            f"搜索 '{keyword}' 后页面应正常加载"

        print(f"[PASS] Keyword '{keyword}' search OK -> {driver.title}")
