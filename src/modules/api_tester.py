"""
接口自动化测试模块
提供 API 测试用例管理、执行测试、历史记录功能
"""

import json
import pandas as pd
import requests
from modules.data_manager import DataManager


class APITester:
    """接口自动化测试器"""
    
    def __init__(self, data_manager: DataManager = None):
        """
        初始化 API 测试器
        
        Args:
            data_manager: 数据管理器实例
        """
        self.data_manager = data_manager or DataManager()
        self.test_cases_file = "api_test_data.json"
        self.history_file = "api_test_history.json"
        self.test_cases = self.data_manager.load_json(self.test_cases_file, [])
        self.history = self.data_manager.load_json(self.history_file, [])
    
    def _save_test_cases(self):
        """保存测试用例"""
        self.data_manager.save_json(self.test_cases_file, self.test_cases)
    
    def _save_history(self):
        """保存测试历史"""
        self.data_manager.save_json(self.history_file, self.history)
    
    def add_api_test(self, name: str, method: str, url: str, 
                     headers: str, body: str, expected_status: int = 200) -> tuple:
        """
        添加 API 测试用例
        
        Args:
            name: 接口名称
            method: 请求方法
            url: 接口 URL
            headers: 请求头 (JSON 字符串)
            body: 请求体 (JSON 字符串)
            expected_status: 预期状态码
            
        Returns:
            (成功标志，消息/测试用例)
        """
        try:
            headers_dict = json.loads(headers) if headers else {}
            body_dict = json.loads(body) if body else {}
        except json.JSONDecodeError:
            return False, "❌ Headers 或 Body 的 JSON 格式错误"
        
        test_case = {
            "id": len(self.test_cases) + 1,
            "name": name,
            "method": method,
            "url": url,
            "headers": headers_dict,
            "body": body_dict,
            "expected_status": expected_status,
            "created_at": self.data_manager.get_timestamp()
        }
        self.test_cases.append(test_case)
        self._save_test_cases()
        return True, test_case
    
    def run_api_test(self, url: str, method: str = "GET", 
                     headers: str = "", body: str = "", 
                     expected_status: int = 200) -> dict:
        """
        运行 API 测试
        
        Args:
            url: 接口 URL
            method: 请求方法
            headers: 请求头 (JSON 字符串)
            body: 请求体 (JSON 字符串)
            expected_status: 预期状态码
            
        Returns:
            测试结果字典
        """
        try:
            headers_dict = json.loads(headers) if headers else {}
            body_dict = json.loads(body) if body else {}
            
            # 发送请求
            method = method.upper()
            if method == "GET":
                response = requests.get(url, headers=headers_dict, timeout=30)
            elif method == "POST":
                response = requests.post(url, headers=headers_dict, json=body_dict, timeout=30)
            elif method == "PUT":
                response = requests.put(url, headers=headers_dict, json=body_dict, timeout=30)
            elif method == "DELETE":
                response = requests.delete(url, headers=headers_dict, timeout=30)
            else:
                return {"error": f"不支持的 HTTP 方法：{method}"}
            
            result = {
                "status_code": response.status_code,
                "headers": dict(response.headers),
                "body": response.text[:5000],
                "time": f"{response.elapsed.total_seconds():.3f}s",
                "passed": response.status_code == expected_status
            }
            
            # 记录历史
            history_record = {
                "url": url,
                "method": method,
                "status_code": response.status_code,
                "expected_status": expected_status,
                "passed": response.status_code == expected_status,
                "time": self.data_manager.get_timestamp(),
                "response_time": result["time"]
            }
            self.history.append(history_record)
            self._save_history()
            
            return result
            
        except requests.exceptions.RequestException as e:
            return {"error": f"请求失败：{str(e)}"}
        except Exception as e:
            return {"error": f"执行失败：{str(e)}"}
    
    def get_test_cases_df(self) -> pd.DataFrame:
        """获取测试用例列表 DataFrame"""
        df = pd.DataFrame(self.test_cases)
        if len(df) > 0:
            df = df.drop(columns=['headers', 'body'], errors='ignore')
        return df

    def update_api_test(self, test_id: int, name: str = None, method: str = None,
                        url: str = None, headers: str = None, body: str = None,
                        expected_status: int = None) -> bool:
        """
        更新 API 测试用例

        Args:
            test_id: 测试用例 ID
            name: 新接口名称
            method: 新请求方法
            url: 新接口 URL
            headers: 新请求头 (JSON 字符串)
            body: 新请求体 (JSON 字符串)
            expected_status: 新预期状态码

        Returns:
            是否更新成功
        """
        for test_case in self.test_cases:
            if test_case["id"] == test_id:
                if name:
                    test_case["name"] = name
                if method:
                    test_case["method"] = method
                if url:
                    test_case["url"] = url
                if headers:
                    try:
                        test_case["headers"] = json.loads(headers)
                    except json.JSONDecodeError:
                        return False
                if body:
                    try:
                        test_case["body"] = json.loads(body)
                    except json.JSONDecodeError:
                        return False
                if expected_status:
                    test_case["expected_status"] = expected_status
                self._save_test_cases()
                return True
        return False

    def delete_api_test(self, test_id: int) -> bool:
        """
        删除 API 测试用例

        Args:
            test_id: 测试用例 ID

        Returns:
            是否删除成功
        """
        for i, test_case in enumerate(self.test_cases):
            if test_case["id"] == test_id:
                self.test_cases.pop(i)
                self._save_test_cases()
                return True
        return False

    def get_history_df(self) -> pd.DataFrame:
        """获取测试历史 DataFrame"""
        return pd.DataFrame(self.history)
