# 🧪 测试平台

基于 Streamlit 的测试管理平台，集成禅道管理、用例管理、接口自动化测试和 AI 智能助手。

## 🚀 快速开始

### 1. 安装依赖
```bash
.venv\Scripts\pip install -r requirements.txt
```

### 2. 启动服务
双击运行 `启动测试平台.bat`

或命令行启动：
```bash
.venv\Scripts\streamlit run src\app.py --server.port 7861
```

### 3. 访问系统
浏览器打开：**http://localhost:7861**

## 📋 功能模块

### 📋 禅道管理
- 需求管理：添加/查看需求，设置优先级
- 任务管理：分配任务，预估工时
- 缺陷管理：记录缺陷，设置严重程度

### 📝 用例管理
- Excel/CSV文件批量上传
- 手动添加测试用例
- 用例执行记录

### 🚀 接口自动化
- 添加 API 测试用例（GET/POST/PUT/DELETE）
- 执行测试并查看结果
- 测试历史记录

### 🤖 AI 智能助手
- 智能对话，支持多轮上下文
- 聊天记录自动保存
- 一键清空历史

## 📁 项目结构

```
my_project/
├── src/
│   ├── app.py                  # 主程序入口
│   └── modules/                # 功能模块
│       ├── __init__.py
│       ├── data_manager.py     # 数据管理
│       ├── zenao_manager.py    # 禅道管理
│       ├── case_manager.py     # 用例管理
│       ├── api_tester.py       # 接口自动化
│       └── ai_chat.py          # AI 聊天
├── data/                       # 数据存储目录
│   ├── zenao_data.json
│   ├── cases_data.json
│   ├── api_test_data.json
│   ├── api_test_history.json
│   └── chat_history.json
├── requirements.txt            # 项目依赖
└── 启动测试平台.bat            # 启动脚本
```

## ⚙️ AI 配置

编辑 `src/modules/ai_chat.py` 文件中的 `AI_CONFIG`：

```python
AI_CONFIG = {
    "api_key": "sk-your-api-key-here",  # 替换为你的 API Key
    "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1",
    "model_name": "qwen-plus",
}
```

## 💾 数据备份

所有数据保存在 `data/` 目录，定期备份该目录即可。

## ❓ 常见问题

**Q: 端口被占用怎么办？**  
A: 修改启动命令中的 `--server.port 7861` 为其他端口。

**Q: 用例上传失败？**  
A: 确保 Excel/CSV 文件包含：用例编号、用例标题、前置条件、测试步骤、预期结果。

**Q: AI 无法使用？**  
A: 检查 `src/modules/ai_chat.py` 中的 API Key 是否正确配置。
