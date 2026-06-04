"""
AI 聊天模块
提供 AI 智能对话功能
"""

import json
from openai import OpenAI
from modules.data_manager import DataManager


# ==================== AI 配置 ====================
# 在此处配置你的 API 信息
AI_CONFIG = {
    "api_key": "sk-1ab1d07f31f34459a2020e1985efce60",  # 替换为你的 API Key
    "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1",  # API 基础 URL
    "model_name": "qwen-plus",  # 模型名称
}
# ==========================================


class AIChatManager:
    """AI 聊天管理器"""
    
    def __init__(self, data_manager: DataManager = None):
        """
        初始化 AI 聊天管理器
        
        Args:
            data_manager: 数据管理器实例
        """
        self.data_manager = data_manager or DataManager()
        self.chat_history_file = "chat_history.json"
        self.messages = self.data_manager.load_json(self.chat_history_file, [])
        
        # 使用配置中的 API 信息
        self.api_key = AI_CONFIG["api_key"]
        self.base_url = AI_CONFIG["base_url"]
        self.model_name = AI_CONFIG["model_name"]
    
    def _save(self):
        """保存聊天记录"""
        self.data_manager.save_json(self.chat_history_file, self.messages)
    
    def is_configured(self) -> bool:
        """检查 API 是否已配置"""
        return bool(self.api_key) and self.api_key != "sk-your-api-key-here"
    
    def add_message(self, role: str, content: str):
        """
        添加消息
        
        Args:
            role: 角色（user/assistant）
            content: 消息内容
        """
        self.messages.append({"role": role, "content": content})
        self._save()
    
    def clear_history(self):
        """清空聊天历史"""
        self.messages = []
        self._save()
    
    def get_messages(self, limit: int = None) -> list:
        """
        获取消息列表
        
        Args:
            limit: 限制返回数量（None 表示全部）
            
        Returns:
            消息列表
        """
        if limit:
            return self.messages[-limit:]
        return self.messages
    
    def chat(self, prompt: str, max_messages: int = 10) -> tuple:
        """
        与 AI 对话
        
        Args:
            prompt: 用户输入
            max_messages: 发送的最大历史消息数
            
        Returns:
            (成功标志，AI 回复/错误消息)
        """
        if not self.is_configured():
            return False, "请先在代码中配置 API Key"
        
        # 添加用户消息
        self.add_message("user", prompt)
        
        try:
            # 准备发送给 API 的消息
            messages = [
                {"role": m["role"], "content": m["content"]} 
                for m in self.messages[-max_messages:]
            ]
            
            # 调用 AI API
            client = OpenAI(api_key=self.api_key, base_url=self.base_url)
            response = client.chat.completions.create(
                model=self.model_name,
                messages=messages,
                max_tokens=2000,
                temperature=0.7
            )
            
            assistant_response = response.choices[0].message.content
            
            # 添加助手消息
            self.add_message("assistant", assistant_response)
            
            return True, assistant_response
            
        except Exception as e:
            error_msg = f"❌ 调用失败：{str(e)}"
            self.add_message("assistant", error_msg)
            return False, error_msg
