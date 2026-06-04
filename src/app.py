"""
测试平台主程序 - Streamlit 版本
集成禅道管理、用例管理、接口自动化测试和 AI 聊天功能
"""

import importlib
import streamlit as st

# 强制重新加载模块，确保使用最新代码
import modules.data_manager
import modules.zenao_manager
import modules.case_manager
import modules.api_tester
import modules.ai_chat
import ui_components
import pages

importlib.reload(modules.data_manager)
importlib.reload(modules.zenao_manager)
importlib.reload(modules.case_manager)
importlib.reload(modules.api_tester)
importlib.reload(modules.ai_chat)
importlib.reload(ui_components)
importlib.reload(pages)

from modules.data_manager import DataManager
from modules.zenao_manager import ZenaoManager
from modules.case_manager import CaseManager
from modules.api_tester import APITester
from modules.ai_chat import AIChatManager
from pages import render_zenao, render_cases, render_api, render_ai_chat

# 设置页面配置
st.set_page_config(page_title="测试平台", layout="wide", page_icon="🧪")


def init_managers():
    """初始化管理器并存储到 session_state"""
    data_manager = DataManager()
    managers = {
        'data': data_manager,
        'zenao': ZenaoManager(data_manager),
        'case': CaseManager(data_manager),
        'api': APITester(data_manager),
        'ai': AIChatManager(data_manager),
    }
    st.session_state.managers = managers
    return managers


def main():
    st.title("🧪 测试平台")
    st.markdown("集成禅道管理、用例管理、接口自动化测试和 AI 智能助手")

    managers = init_managers()

    menu = st.sidebar.radio(
        "选择模块",
        ["📋 禅道管理", "📝 用例管理", "🚀 接口自动化", "🤖 AI 智能助手"]
    )

    if menu == "📋 禅道管理":
        render_zenao(managers['zenao'])
    elif menu == "📝 用例管理":
        render_cases(managers['case'])
    elif menu == "🚀 接口自动化":
        render_api(managers['api'])
    elif menu == "🤖 AI 智能助手":
        render_ai_chat(managers['ai'])


if __name__ == "__main__":
    main()
