"""
数据管理模块
负责所有数据的加载和保存
"""

import json
import os
from datetime import datetime


class DataManager:
    """数据管理器"""
    
    def __init__(self, data_dir: str = None):
        """
        初始化数据管理器
        
        Args:
            data_dir: 数据存储目录
        """
        if data_dir is None:
            data_dir = os.path.join(os.path.dirname(__file__), "..", "data")
        self.data_dir = data_dir
        os.makedirs(self.data_dir, exist_ok=True)
    
    def _get_filepath(self, filename: str) -> str:
        """获取文件完整路径"""
        return os.path.join(self.data_dir, filename)
    
    def load_json(self, filename: str, default=None):
        """
        加载 JSON 文件
        
        Args:
            filename: 文件名
            default: 默认值
            
        Returns:
            加载的数据或默认值
        """
        filepath = self._get_filepath(filename)
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        return default if default is not None else {}
    
    def save_json(self, filename: str, data):
        """
        保存 JSON 文件
        
        Args:
            filename: 文件名
            data: 要保存的数据
        """
        filepath = self._get_filepath(filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def get_timestamp(self) -> str:
        """获取当前时间戳"""
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
