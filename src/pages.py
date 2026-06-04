"""
页面渲染模块
提供所有页面的渲染功能
"""

import pandas as pd
import os
import streamlit as st

from ui_components import (
    edit_requirement_dialog, delete_requirement_dialog,
    edit_task_dialog, delete_task_dialog,
    edit_bug_dialog, delete_bug_dialog,
    edit_case_dialog, delete_case_dialog,
    edit_api_test_dialog, delete_api_test_dialog,
)


def render_zenao(zenao_mgr):
    """渲染禅道管理界面"""
    st.header("📋 禅道管理")
    data = zenao_mgr.get_all_data()
    tab1, tab2, tab3 = st.tabs(["需求管理", "任务管理", "缺陷管理"])

    with tab1:
        st.subheader("添加需求")
        col1, col2 = st.columns([1, 2])
        with col1:
            req_title = st.text_input("需求标题", key="req_title")
            req_desc = st.text_area("需求描述", key="req_desc")
            req_priority = st.selectbox("优先级", ["高", "中", "低"], key="req_priority")
            if st.button("添加需求", key="add_req"):
                req = zenao_mgr.add_requirement(req_title, req_desc, req_priority)
                st.success(f"✅ 需求添加成功！ID: {req['id']}")
                st.rerun()
        with col2:
            st.subheader("需求列表")
            if data["requirements"]:
                cols = st.columns([0.5, 2, 3, 1, 1, 1, 1])
                for i, header in enumerate(["ID", "标题", "描述", "优先级", "状态", "操作", ""]):
                    cols[i].markdown(f"**{header}**")
                for r in data["requirements"]:
                    cols = st.columns([0.5, 2, 3, 1, 1, 1, 1])
                    cols[0].write(str(r['id']))
                    cols[1].write(r['title'])
                    cols[2].write(r['description'][:20] + "..." if len(r['description']) > 20 else r['description'])
                    cols[3].write(r['priority'])
                    cols[4].write(r['status'])
                    with cols[5]:
                        with st.popover("✏️", key=f"edit_req_pop_{r['id']}"):
                            edit_requirement_dialog(r['id'])
                    with cols[6]:
                        with st.popover("🗑️", key=f"del_req_pop_{r['id']}"):
                            delete_requirement_dialog(r['id'])
            else:
                st.info("暂无需求")

    with tab2:
        st.subheader("添加任务")
        col1, col2 = st.columns([1, 2])
        with col1:
            task_title = st.text_input("任务标题", key="task_title")
            task_assignee = st.text_input("负责人", key="task_assignee")
            task_duration = st.number_input("预估工时 (小时)", value=8, key="task_duration")
            if st.button("添加任务", key="add_task"):
                task = zenao_mgr.add_task(task_title, task_assignee, task_duration)
                st.success(f"✅ 任务添加成功！ID: {task['id']}")
                st.rerun()
        with col2:
            st.subheader("任务列表")
            if data["tasks"]:
                cols = st.columns([0.5, 2, 2, 1, 1, 1, 1])
                for i, header in enumerate(["ID", "标题", "负责人", "工时", "状态", "操作", ""]):
                    cols[i].markdown(f"**{header}**")
                for t in data["tasks"]:
                    cols = st.columns([0.5, 2, 2, 1, 1, 1, 1])
                    cols[0].write(str(t['id']))
                    cols[1].write(t['title'])
                    cols[2].write(t['assignee'])
                    cols[3].write(str(t['duration']))
                    cols[4].write(t['status'])
                    with cols[5]:
                        with st.popover("✏️", key=f"edit_task_pop_{t['id']}"):
                            edit_task_dialog(t['id'])
                    with cols[6]:
                        with st.popover("🗑️", key=f"del_task_pop_{t['id']}"):
                            delete_task_dialog(t['id'])
            else:
                st.info("暂无任务")

    with tab3:
        st.subheader("添加缺陷")
        col1, col2 = st.columns([1, 2])
        with col1:
            bug_title = st.text_input("缺陷标题", key="bug_title")
            bug_severity = st.selectbox("严重程度", ["致命", "严重", "一般", "提示"], key="bug_severity")
            bug_steps = st.text_area("复现步骤", key="bug_steps")
            if st.button("添加缺陷", key="add_bug"):
                bug = zenao_mgr.add_bug(bug_title, bug_severity, bug_steps)
                st.success(f"✅ 缺陷添加成功！ID: {bug['id']}")
                st.rerun()
        with col2:
            st.subheader("缺陷列表")
            if data["bugs"]:
                cols = st.columns([0.5, 2, 2, 1, 1, 1])
                for i, header in enumerate(["ID", "标题", "严重程度", "状态", "操作", ""]):
                    cols[i].markdown(f"**{header}**")
                for b in data["bugs"]:
                    cols = st.columns([0.5, 2, 2, 1, 1, 1])
                    cols[0].write(str(b['id']))
                    cols[1].write(b['title'])
                    cols[2].write(b['severity'])
                    cols[3].write(b['status'])
                    with cols[4]:
                        with st.popover("✏️", key=f"edit_bug_pop_{b['id']}"):
                            edit_bug_dialog(b['id'])
                    with cols[5]:
                        with st.popover("🗑️", key=f"del_bug_pop_{b['id']}"):
                            delete_bug_dialog(b['id'])
            else:
                st.info("暂无缺陷")


def render_cases(case_mgr):
    """渲染用例管理界面"""
    st.header("📝 用例管理")
    tab1, tab2 = st.tabs(["上传用例", "用例列表"])

    with tab1:
        st.subheader("上传 Excel/CSV 文件")
        uploaded_file = st.file_uploader("选择文件", type=['xlsx', 'xls', 'csv'], key="case_upload")
        if uploaded_file:
            try:
                if uploaded_file.name.endswith('.csv'):
                    df = pd.read_csv(uploaded_file, encoding='utf-8')
                else:
                    df = pd.read_excel(uploaded_file)

                required_cols = ['用例编号', '用例标题', '前置条件', '测试步骤', '预期结果']
                missing_cols = [col for col in required_cols if col not in df.columns]
                if missing_cols:
                    st.error(f"❌ 缺少必要列：{', '.join(missing_cols)}")
                else:
                    temp_path = os.path.join(os.getcwd(), "temp_upload.csv")
                    with open(temp_path, 'wb') as f:
                        f.write(uploaded_file.getvalue())
                    success, msg = case_mgr.upload_cases(temp_path)
                    os.remove(temp_path)
                    st.success(msg)
                    st.rerun()
            except Exception as e:
                st.error(f"❌ 上传失败：{str(e)}")

        st.divider()
        st.subheader("手动添加用例")
        col1, col2 = st.columns([1, 2])
        with col1:
            case_id = st.text_input("用例编号", placeholder="如：TC001", key="manual_case_id")
            case_title = st.text_input("用例标题", key="manual_case_title")
            case_precondition = st.text_area("前置条件", key="manual_case_precondition")
            case_steps = st.text_area("测试步骤", key="manual_case_steps")
            case_expected = st.text_area("预期结果", key="manual_case_expected")
            if st.button("添加用例", key="add_case"):
                case_mgr.add_case(case_id, case_title, case_precondition, case_steps, case_expected)
                st.success("✅ 用例添加成功！")
                st.rerun()

    with tab2:
        st.subheader("用例列表")
        if len(case_mgr.cases) > 0:
            cols = st.columns([1, 3, 2, 2, 2, 1, 1])
            for i, header in enumerate(["用例编号", "用例标题", "前置条件", "测试步骤", "预期结果", "操作", ""]):
                cols[i].markdown(f"**{header}**")
            for i, case in enumerate(case_mgr.cases):
                cols = st.columns([1, 3, 2, 2, 2, 1, 1])
                cols[0].write(case.get('用例编号', ''))
                cols[1].write(case.get('用例标题', ''))
                cols[2].write(case.get('前置条件', '')[:10] + "..." if len(case.get('前置条件', '')) > 10 else case.get('前置条件', ''))
                cols[3].write(case.get('测试步骤', '')[:10] + "..." if len(case.get('测试步骤', '')) > 10 else case.get('测试步骤', ''))
                cols[4].write(case.get('预期结果', '')[:10] + "..." if len(case.get('预期结果', '')) > 10 else case.get('预期结果', ''))
                with cols[5]:
                    with st.popover("✏️", key=f"edit_case_pop_{i}"):
                        edit_case_dialog(i)
                with cols[6]:
                    with st.popover("🗑️", key=f"del_case_pop_{i}"):
                        delete_case_dialog(i)
        else:
            st.info("暂无用例")


def render_api(api_mgr):
    """渲染接口自动化界面"""
    st.header("🚀 接口自动化")
    tab1, tab2, tab3 = st.tabs(["添加测试", "执行测试", "测试历史"])

    with tab1:
        st.subheader("添加 API 测试用例")
        col1, col2 = st.columns([1, 1])
        with col1:
            api_name = st.text_input("接口名称", key="api_name")
            api_method = st.selectbox("请求方法", ["GET", "POST", "PUT", "DELETE"], key="api_method")
            api_url = st.text_input("接口 URL", key="api_url")
            api_headers = st.text_area("请求头 (JSON)", value='{"Content-Type": "application/json"}', key="api_headers")
            api_body = st.text_area("请求体 (JSON)", key="api_body")
            api_expected = st.number_input("预期状态码", value=200, key="api_expected")

            if st.button("添加测试用例", key="add_api_test"):
                success, result = api_mgr.add_api_test(
                    api_name, api_method, api_url, api_headers, api_body, api_expected
                )
                if success:
                    st.success(f"✅ API 测试用例添加成功！ID: {result['id']}")
                    st.rerun()
                else:
                    st.error(result)

        with col2:
            st.subheader("测试用例列表")
            if len(api_mgr.test_cases) > 0:
                cols = st.columns([0.5, 2, 1, 3, 1, 1, 1])
                for i, header in enumerate(["ID", "名称", "方法", "URL", "预期", "操作", ""]):
                    cols[i].markdown(f"**{header}**")
                for t in api_mgr.test_cases:
                    cols = st.columns([0.5, 2, 1, 3, 1, 1, 1])
                    cols[0].write(str(t['id']))
                    cols[1].write(t.get('name', ''))
                    cols[2].write(t.get('method', ''))
                    cols[3].write(t.get('url', '')[:30] + "..." if len(t.get('url', '')) > 30 else t.get('url', ''))
                    cols[4].write(str(t.get('expected_status', 200)))
                    with cols[5]:
                        with st.popover("✏️", key=f"edit_api_pop_{t['id']}"):
                            edit_api_test_dialog(t['id'])
                    with cols[6]:
                        with st.popover("🗑️", key=f"del_api_pop_{t['id']}"):
                            delete_api_test_dialog(t['id'])
            else:
                st.info("暂无测试用例")

    with tab2:
        st.subheader("执行 API 测试")
        col1, col2 = st.columns([1, 2])
        with col1:
            test_id = st.number_input("测试用例 ID(选填)", value=0, key="run_test_id")
            run_url = st.text_input("接口 URL", key="run_url")
            run_method = st.selectbox("请求方法", ["GET", "POST", "PUT", "DELETE"], key="run_method")
            run_headers = st.text_area("请求头 (JSON)", key="run_headers")
            run_body = st.text_area("请求体 (JSON)", key="run_body")

            if st.button("🚀 执行测试", key="run_test"):
                result = api_mgr.run_api_test(run_url, run_method, run_headers, run_body)
                if "error" in result:
                    st.error(result["error"])
                else:
                    with col2:
                        st.subheader("测试结果")
                        status_color = "🟢" if result["passed"] else "🔴"
                        st.metric("状态码", f"{result['status_code']} {status_color}")
                        st.metric("响应时间", result["time"])
                        st.metric("是否通过", "✅ 通过" if result["passed"] else "❌ 未通过")
                        st.json(result["headers"])
                        st.text_area("响应体", value=result["body"], height=300)

    with tab3:
        st.subheader("测试历史")
        df = api_mgr.get_history_df()
        if len(df) > 0:
            st.dataframe(df, use_container_width=True, height=400)
        else:
            st.info("暂无测试历史")


def render_ai_chat(ai_mgr):
    """渲染 AI 聊天界面"""
    st.header("🤖 AI 智能助手")

    with st.sidebar:
        st.subheader("⚙️ 操作")
        if st.button("🗑️ 清空聊天历史"):
            ai_mgr.clear_history()
            st.rerun()

    for message in ai_mgr.get_messages():
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("请输入你的问题..."):
        if not ai_mgr.is_configured():
            st.error("请先在代码中配置 API Key（编辑 src/modules/ai_chat.py 文件中的 AI_CONFIG）")
            return

        ai_mgr.add_message("user", prompt)
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("AI 正在思考中..."):
                success, response = ai_mgr.chat(prompt)
                st.markdown(response)
