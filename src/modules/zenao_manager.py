"""
禅道管理模块
提供需求管理、任务管理、缺陷管理功能
"""

import pandas as pd
from modules.data_manager import DataManager


class ZenaoManager:
    """禅道功能管理器"""
    
    def __init__(self, data_manager: DataManager = None):
        """
        初始化禅道管理器
        
        Args:
            data_manager: 数据管理器实例
        """
        self.data_manager = data_manager or DataManager()
        self.data_file = "zenao_data.json"
        self.data = self.data_manager.load_json(self.data_file, {
            "requirements": [],
            "tasks": [],
            "bugs": []
        })
    
    def _save(self):
        """保存数据"""
        self.data_manager.save_json(self.data_file, self.data)
    
    def add_requirement(self, title: str, desc: str, priority: str, status: str = "未开始") -> dict:
        """
        添加需求
        
        Args:
            title: 需求标题
            desc: 需求描述
            priority: 优先级（高/中/低）
            status: 状态
            
        Returns:
            添加的需求对象
        """
        req = {
            "id": len(self.data["requirements"]) + 1,
            "title": title,
            "description": desc,
            "priority": priority,
            "status": status,
            "created_at": self.data_manager.get_timestamp()
        }
        self.data["requirements"].append(req)
        self._save()
        return req
    
    def add_task(self, title: str, assignee: str, duration: int, status: str = "未开始") -> dict:
        """
        添加任务
        
        Args:
            title: 任务标题
            assignee: 负责人
            duration: 预估工时 (小时)
            status: 状态
            
        Returns:
            添加的任务对象
        """
        task = {
            "id": len(self.data["tasks"]) + 1,
            "title": title,
            "assignee": assignee,
            "duration": duration,
            "status": status,
            "created_at": self.data_manager.get_timestamp()
        }
        self.data["tasks"].append(task)
        self._save()
        return task
    
    def add_bug(self, title: str, severity: str, steps: str, status: str = "新建") -> dict:
        """
        添加缺陷
        
        Args:
            title: 缺陷标题
            severity: 严重程度（致命/严重/一般/提示）
            steps: 复现步骤
            status: 状态
            
        Returns:
            添加的缺陷对象
        """
        bug = {
            "id": len(self.data["bugs"]) + 1,
            "title": title,
            "severity": severity,
            "steps": steps,
            "status": status,
            "created_at": self.data_manager.get_timestamp()
        }
        self.data["bugs"].append(bug)
        self._save()
        return bug
    
    def get_all_data(self) -> dict:
        """获取所有数据"""
        return self.data
    
    def get_requirements_df(self) -> pd.DataFrame:
        """获取需求列表 DataFrame"""
        return pd.DataFrame(self.data["requirements"])
    
    def get_tasks_df(self) -> pd.DataFrame:
        """获取任务列表 DataFrame"""
        return pd.DataFrame(self.data["tasks"])
    
    def get_bugs_df(self) -> pd.DataFrame:
        """获取缺陷列表 DataFrame"""
        return pd.DataFrame(self.data["bugs"])

    def update_requirement(self, req_id: int, title: str = None, desc: str = None,
                           priority: str = None, status: str = None) -> bool:
        """
        更新需求

        Args:
            req_id: 需求 ID
            title: 新标题
            desc: 新描述
            priority: 新优先级
            status: 新状态

        Returns:
            是否更新成功
        """
        for req in self.data["requirements"]:
            if req["id"] == req_id:
                if title:
                    req["title"] = title
                if desc:
                    req["description"] = desc
                if priority:
                    req["priority"] = priority
                if status:
                    req["status"] = status
                self._save()
                return True
        return False

    def delete_requirement(self, req_id: int) -> bool:
        """
        删除需求

        Args:
            req_id: 需求 ID

        Returns:
            是否删除成功
        """
        for i, req in enumerate(self.data["requirements"]):
            if req["id"] == req_id:
                self.data["requirements"].pop(i)
                self._save()
                return True
        return False

    def update_task(self, task_id: int, title: str = None, assignee: str = None,
                    duration: int = None, status: str = None) -> bool:
        """
        更新任务

        Args:
            task_id: 任务 ID
            title: 新标题
            assignee: 新负责人
            duration: 新预估工时
            status: 新状态

        Returns:
            是否更新成功
        """
        for task in self.data["tasks"]:
            if task["id"] == task_id:
                if title:
                    task["title"] = title
                if assignee:
                    task["assignee"] = assignee
                if duration:
                    task["duration"] = duration
                if status:
                    task["status"] = status
                self._save()
                return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """
        删除任务

        Args:
            task_id: 任务 ID

        Returns:
            是否删除成功
        """
        for i, task in enumerate(self.data["tasks"]):
            if task["id"] == task_id:
                self.data["tasks"].pop(i)
                self._save()
                return True
        return False

    def update_bug(self, bug_id: int, title: str = None, severity: str = None,
                   steps: str = None, status: str = None) -> bool:
        """
        更新缺陷

        Args:
            bug_id: 缺陷 ID
            title: 新标题
            severity: 新严重程度
            steps: 新复现步骤
            status: 新状态

        Returns:
            是否更新成功
        """
        for bug in self.data["bugs"]:
            if bug["id"] == bug_id:
                if title:
                    bug["title"] = title
                if severity:
                    bug["severity"] = severity
                if steps:
                    bug["steps"] = steps
                if status:
                    bug["status"] = status
                self._save()
                return True
        return False

    def delete_bug(self, bug_id: int) -> bool:
        """
        删除缺陷

        Args:
            bug_id: 缺陷 ID

        Returns:
            是否删除成功
        """
        for i, bug in enumerate(self.data["bugs"]):
            if bug["id"] == bug_id:
                self.data["bugs"].pop(i)
                self._save()
                return True
        return False
