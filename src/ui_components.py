"""
UI 组件模块
提供所有弹窗和 UI 组件功能
"""

import json
import streamlit as st


# ==================== 禅道管理弹窗 ====================
def edit_requirement_dialog(req_id: int):
    """编辑需求弹窗内容"""
    zenao_mgr = st.session_state.managers['zenao']
    req = next((r for r in zenao_mgr.data["requirements"] if r['id'] == req_id), None)
    if not req:
        st.error("需求不存在")
        return

    key_title = f'edit_req_title_{req_id}'
    key_desc = f'edit_req_desc_{req_id}'
    key_priority = f'edit_req_priority_{req_id}'
    key_status = f'edit_req_status_{req_id}'

    if key_title not in st.session_state:
        st.session_state[key_title] = req['title']
    if key_desc not in st.session_state:
        st.session_state[key_desc] = req['description']
    if key_priority not in st.session_state:
        st.session_state[key_priority] = req['priority']
    if key_status not in st.session_state:
        st.session_state[key_status] = req['status']

    title = st.text_input("标题", value=st.session_state[key_title], key=f"input_title_{req_id}")
    desc = st.text_area("描述", value=st.session_state[key_desc], key=f"input_desc_{req_id}")
    priority = st.selectbox("优先级", ["高", "中", "低"],
                           index=["高", "中", "低"].index(st.session_state[key_priority]),
                           key=f"input_priority_{req_id}")
    status = st.selectbox("状态", ["未开始", "进行中", "已完成"],
                         index=["未开始", "进行中", "已完成"].index(st.session_state[key_status]) if st.session_state[key_status] in ["未开始", "进行中", "已完成"] else 0,
                         key=f"input_status_{req_id}")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("💾 保存", key=f"save_req_{req_id}"):
            zenao_mgr.update_requirement(req_id, title, desc, priority, status)
            for k in [key_title, key_desc, key_priority, key_status]:
                st.session_state.pop(k, None)
            st.success("保存成功！")
            st.rerun()
    with col2:
        if st.button("❌ 取消", key=f"cancel_req_{req_id}"):
            for k in [key_title, key_desc, key_priority, key_status]:
                st.session_state.pop(k, None)
            st.rerun()


def delete_requirement_dialog(req_id: int):
    """删除需求确认弹窗内容"""
    zenao_mgr = st.session_state.managers['zenao']
    req = next((r for r in zenao_mgr.data["requirements"] if r['id'] == req_id), None)
    st.warning(f"确定要删除需求：{req['title'] if req else 'ID:' + str(req_id)} 吗？")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("✅ 是", key=f"confirm_del_req_{req_id}"):
            zenao_mgr.delete_requirement(req_id)
            st.success("删除成功！")
            st.rerun()
    with col2:
        if st.button("❌ 否", key=f"cancel_del_req_{req_id}"):
            st.rerun()


def edit_task_dialog(task_id: int):
    """编辑任务弹窗内容"""
    zenao_mgr = st.session_state.managers['zenao']
    task = next((t for t in zenao_mgr.data["tasks"] if t['id'] == task_id), None)
    if not task:
        st.error("任务不存在")
        return

    key_title = f'edit_task_title_{task_id}'
    key_assignee = f'edit_task_assignee_{task_id}'
    key_duration = f'edit_task_duration_{task_id}'
    key_status = f'edit_task_status_{task_id}'

    if key_title not in st.session_state:
        st.session_state[key_title] = task['title']
    if key_assignee not in st.session_state:
        st.session_state[key_assignee] = task['assignee']
    if key_duration not in st.session_state:
        st.session_state[key_duration] = task['duration']
    if key_status not in st.session_state:
        st.session_state[key_status] = task['status']

    title = st.text_input("标题", value=st.session_state[key_title], key=f"input_task_title_{task_id}")
    assignee = st.text_input("负责人", value=st.session_state[key_assignee], key=f"input_task_assignee_{task_id}")
    duration = st.number_input("预估工时 (小时)", value=int(st.session_state[key_duration]), key=f"input_task_duration_{task_id}")
    status = st.selectbox("状态", ["未开始", "进行中", "已完成"],
                         index=["未开始", "进行中", "已完成"].index(st.session_state[key_status]) if st.session_state[key_status] in ["未开始", "进行中", "已完成"] else 0,
                         key=f"input_task_status_{task_id}")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("💾 保存", key=f"save_task_{task_id}"):
            zenao_mgr.update_task(task_id, title, assignee, duration, status)
            for k in [key_title, key_assignee, key_duration, key_status]:
                st.session_state.pop(k, None)
            st.success("保存成功！")
            st.rerun()
    with col2:
        if st.button("❌ 取消", key=f"cancel_task_{task_id}"):
            for k in [key_title, key_assignee, key_duration, key_status]:
                st.session_state.pop(k, None)
            st.rerun()


def delete_task_dialog(task_id: int):
    """删除任务确认弹窗内容"""
    zenao_mgr = st.session_state.managers['zenao']
    task = next((t for t in zenao_mgr.data["tasks"] if t['id'] == task_id), None)
    st.warning(f"确定要删除任务：{task['title'] if task else 'ID:' + str(task_id)} 吗？")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("✅ 是", key=f"confirm_del_task_{task_id}"):
            zenao_mgr.delete_task(task_id)
            st.success("删除成功！")
            st.rerun()
    with col2:
        if st.button("❌ 否", key=f"cancel_del_task_{task_id}"):
            st.rerun()


def edit_bug_dialog(bug_id: int):
    """编辑缺陷弹窗内容"""
    zenao_mgr = st.session_state.managers['zenao']
    bug = next((b for b in zenao_mgr.data["bugs"] if b['id'] == bug_id), None)
    if not bug:
        st.error("缺陷不存在")
        return

    key_title = f'edit_bug_title_{bug_id}'
    key_severity = f'edit_bug_severity_{bug_id}'
    key_steps = f'edit_bug_steps_{bug_id}'
    key_status = f'edit_bug_status_{bug_id}'

    if key_title not in st.session_state:
        st.session_state[key_title] = bug['title']
    if key_severity not in st.session_state:
        st.session_state[key_severity] = bug['severity']
    if key_steps not in st.session_state:
        st.session_state[key_steps] = bug['steps']
    if key_status not in st.session_state:
        st.session_state[key_status] = bug['status']

    title = st.text_input("标题", value=st.session_state[key_title], key=f"input_bug_title_{bug_id}")
    severity = st.selectbox("严重程度", ["致命", "严重", "一般", "提示"],
                           index=["致命", "严重", "一般", "提示"].index(st.session_state[key_severity]),
                           key=f"input_bug_severity_{bug_id}")
    steps = st.text_area("复现步骤", value=st.session_state[key_steps], key=f"input_bug_steps_{bug_id}")
    status = st.selectbox("状态", ["新建", "进行中", "已解决", "已关闭"],
                         index=["新建", "进行中", "已解决", "已关闭"].index(st.session_state[key_status]) if st.session_state[key_status] in ["新建", "进行中", "已解决", "已关闭"] else 0,
                         key=f"input_bug_status_{bug_id}")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("💾 保存", key=f"save_bug_{bug_id}"):
            zenao_mgr.update_bug(bug_id, title, severity, steps, status)
            for k in [key_title, key_severity, key_steps, key_status]:
                st.session_state.pop(k, None)
            st.success("保存成功！")
            st.rerun()
    with col2:
        if st.button("❌ 取消", key=f"cancel_bug_{bug_id}"):
            for k in [key_title, key_severity, key_steps, key_status]:
                st.session_state.pop(k, None)
            st.rerun()


def delete_bug_dialog(bug_id: int):
    """删除缺陷确认弹窗内容"""
    zenao_mgr = st.session_state.managers['zenao']
    bug = next((b for b in zenao_mgr.data["bugs"] if b['id'] == bug_id), None)
    st.warning(f"确定要删除缺陷：{bug['title'] if bug else 'ID:' + str(bug_id)} 吗？")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("✅ 是", key=f"confirm_del_bug_{bug_id}"):
            zenao_mgr.delete_bug(bug_id)
            st.success("删除成功！")
            st.rerun()
    with col2:
        if st.button("❌ 否", key=f"cancel_del_bug_{bug_id}"):
            st.rerun()


# ==================== 用例管理弹窗 ====================
def edit_case_dialog(case_index: int):
    """编辑用例弹窗内容"""
    case_mgr = st.session_state.managers['case']
    if case_index >= len(case_mgr.cases):
        st.error("用例不存在")
        return

    case = case_mgr.cases[case_index]
    key_id = f'edit_case_id_{case_index}'
    key_title = f'edit_case_title_{case_index}'
    key_precondition = f'edit_case_precondition_{case_index}'
    key_steps = f'edit_case_steps_{case_index}'
    key_expected = f'edit_case_expected_{case_index}'

    if key_id not in st.session_state:
        st.session_state[key_id] = case.get('用例编号', '')
    if key_title not in st.session_state:
        st.session_state[key_title] = case.get('用例标题', '')
    if key_precondition not in st.session_state:
        st.session_state[key_precondition] = case.get('前置条件', '')
    if key_steps not in st.session_state:
        st.session_state[key_steps] = case.get('测试步骤', '')
    if key_expected not in st.session_state:
        st.session_state[key_expected] = case.get('预期结果', '')

    case_id = st.text_input("用例编号", value=st.session_state[key_id], key=f"input_case_id_{case_index}")
    title = st.text_input("用例标题", value=st.session_state[key_title], key=f"input_case_title_{case_index}")
    precondition = st.text_area("前置条件", value=st.session_state[key_precondition], key=f"input_case_precondition_{case_index}")
    steps = st.text_area("测试步骤", value=st.session_state[key_steps], key=f"input_case_steps_{case_index}")
    expected = st.text_area("预期结果", value=st.session_state[key_expected], key=f"input_case_expected_{case_index}")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("💾 保存", key=f"save_case_{case_index}"):
            case_mgr.update_case(case_index, case_id, title, precondition, steps, expected)
            for k in [key_id, key_title, key_precondition, key_steps, key_expected]:
                st.session_state.pop(k, None)
            st.success("保存成功！")
            st.rerun()
    with col2:
        if st.button("❌ 取消", key=f"cancel_case_{case_index}"):
            for k in [key_id, key_title, key_precondition, key_steps, key_expected]:
                st.session_state.pop(k, None)
            st.rerun()


def delete_case_dialog(case_index: int):
    """删除用例确认弹窗内容"""
    case_mgr = st.session_state.managers['case']
    case = case_mgr.cases[case_index] if case_index < len(case_mgr.cases) else None
    st.warning(f"确定要删除用例：{case.get('用例标题', 'N/A') if case else 'N/A'} 吗？")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("✅ 是", key=f"confirm_del_case_{case_index}"):
            case_mgr.delete_case(case_index)
            st.success("删除成功！")
            st.rerun()
    with col2:
        if st.button("❌ 否", key=f"cancel_del_case_{case_index}"):
            st.rerun()


# ==================== 接口自动化弹窗 ====================
def edit_api_test_dialog(test_id: int):
    """编辑 API 测试用例弹窗内容"""
    api_mgr = st.session_state.managers['api']
    test_case = next((t for t in api_mgr.test_cases if t['id'] == test_id), None)
    if not test_case:
        st.error("测试用例不存在")
        return

    key_name = f'edit_api_name_{test_id}'
    key_method = f'edit_api_method_{test_id}'
    key_url = f'edit_api_url_{test_id}'
    key_headers = f'edit_api_headers_{test_id}'
    key_body = f'edit_api_body_{test_id}'
    key_expected = f'edit_api_expected_{test_id}'

    if key_name not in st.session_state:
        st.session_state[key_name] = test_case.get('name', '')
    if key_method not in st.session_state:
        st.session_state[key_method] = test_case.get('method', 'GET')
    if key_url not in st.session_state:
        st.session_state[key_url] = test_case.get('url', '')
    if key_headers not in st.session_state:
        st.session_state[key_headers] = json.dumps(test_case.get('headers', {}), ensure_ascii=False)
    if key_body not in st.session_state:
        st.session_state[key_body] = json.dumps(test_case.get('body', {}), ensure_ascii=False)
    if key_expected not in st.session_state:
        st.session_state[key_expected] = test_case.get('expected_status', 200)

    name = st.text_input("接口名称", value=st.session_state[key_name], key=f"input_api_name_{test_id}")
    method = st.selectbox("请求方法", ["GET", "POST", "PUT", "DELETE"],
                         index=["GET", "POST", "PUT", "DELETE"].index(st.session_state[key_method]),
                         key=f"input_api_method_{test_id}")
    url = st.text_input("接口 URL", value=st.session_state[key_url], key=f"input_api_url_{test_id}")
    headers = st.text_area("请求头 (JSON)", value=st.session_state[key_headers], key=f"input_api_headers_{test_id}")
    body = st.text_area("请求体 (JSON)", value=st.session_state[key_body], key=f"input_api_body_{test_id}")
    expected = st.number_input("预期状态码", value=int(st.session_state[key_expected]), key=f"input_api_expected_{test_id}")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("💾 保存", key=f"save_api_{test_id}"):
            api_mgr.update_api_test(test_id, name, method, url, headers, body, expected)
            for k in [key_name, key_method, key_url, key_headers, key_body, key_expected]:
                st.session_state.pop(k, None)
            st.success("保存成功！")
            st.rerun()
    with col2:
        if st.button("❌ 取消", key=f"cancel_api_{test_id}"):
            for k in [key_name, key_method, key_url, key_headers, key_body, key_expected]:
                st.session_state.pop(k, None)
            st.rerun()


def delete_api_test_dialog(test_id: int):
    """删除 API 测试用例确认弹窗内容"""
    api_mgr = st.session_state.managers['api']
    test_case = next((t for t in api_mgr.test_cases if t['id'] == test_id), None)
    st.warning(f"确定要删除测试：{test_case.get('name', 'N/A') if test_case else 'N/A'} 吗？")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("✅ 是", key=f"confirm_del_api_{test_id}"):
            api_mgr.delete_api_test(test_id)
            st.success("删除成功！")
            st.rerun()
    with col2:
        if st.button("❌ 否", key=f"cancel_del_api_{test_id}"):
            st.rerun()
