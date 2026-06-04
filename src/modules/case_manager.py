"""
测试用例管理模块
提供用例上传、手动添加、执行记录功能
"""

import pandas as pd
from modules.data_manager import DataManager


class CaseManager:
    """测试用例管理器"""
    
    def __init__(self, data_manager: DataManager = None):
        """
        初始化用例管理器
        
        Args:
            data_manager: 数据管理器实例
        """
        self.data_manager = data_manager or DataManager()
        self.data_file = "cases_data.json"
        self.cases = self.data_manager.load_json(self.data_file, [])
    
    def _save(self):
        """保存数据"""
        self.data_manager.save_json(self.data_file, self.cases)
    
    def upload_cases(self, file_path: str) -> tuple:
        """
        上传用例文件（Excel 或 CSV）
        
        Args:
            file_path: 文件路径
            
        Returns:
            (成功标志，消息/数据)
        """
        try:
            if file_path.endswith('.csv'):
                df = pd.read_csv(file_path, encoding='utf-8')
            elif file_path.endswith(('.xlsx', '.xls')):
                df = pd.read_excel(file_path)
            else:
                return False, "❌ 不支持的文件格式，请上传 Excel 或 CSV 文件"
            
            # 验证必要列
            required_cols = ['用例编号', '用例标题', '前置条件', '测试步骤', '预期结果']
            missing_cols = [col for col in required_cols if col not in df.columns]
            if missing_cols:
                return False, f"❌ 缺少必要列：{', '.join(missing_cols)}"
            
            # 转换为字典列表
            new_cases = df.to_dict('records')
            self.cases.extend(new_cases)
            self._save()
            
            return True, f"✅ 成功上传 {len(new_cases)} 条用例！"
        except Exception as e:
            return False, f"❌ 上传失败：{str(e)}"
    
    def add_case(self, case_id: str, title: str, precondition: str, 
                 steps: str, expected: str) -> dict:
        """
        手动添加用例
        
        Args:
            case_id: 用例编号
            title: 用例标题
            precondition: 前置条件
            steps: 测试步骤
            expected: 预期结果
            
        Returns:
            添加的用例对象
        """
        case = {
            "用例编号": case_id,
            "用例标题": title,
            "前置条件": precondition,
            "测试步骤": steps,
            "预期结果": expected,
            "实际结果": "",
            "状态": "未执行",
            "执行时间": ""
        }
        self.cases.append(case)
        self._save()
        return case
    
    def get_cases_df(self) -> pd.DataFrame:
        """获取用例列表 DataFrame"""
        return pd.DataFrame(self.cases)

    def update_case(self, case_index: int, case_id: str = None, title: str = None,
                    precondition: str = None, steps: str = None, expected: str = None) -> bool:
        """
        更新用例

        Args:
            case_index: 用例索引
            case_id: 新用例编号
            title: 新用例标题
            precondition: 新前置条件
            steps: 新测试步骤
            expected: 新预期结果

        Returns:
            是否更新成功
        """
        if 0 <= case_index < len(self.cases):
            if case_id:
                self.cases[case_index]["用例编号"] = case_id
            if title:
                self.cases[case_index]["用例标题"] = title
            if precondition:
                self.cases[case_index]["前置条件"] = precondition
            if steps:
                self.cases[case_index]["测试步骤"] = steps
            if expected:
                self.cases[case_index]["预期结果"] = expected
            self._save()
            return True
        return False

    def delete_case(self, case_index: int) -> bool:
        """
        删除用例

        Args:
            case_index: 用例索引

        Returns:
            是否删除成功
        """
        if 0 <= case_index < len(self.cases):
            self.cases.pop(case_index)
            self._save()
            return True
        return False

    def execute_case(self, case_index: int, actual_result: str, status: str) -> bool:
        """
        执行用例
        
        Args:
            case_index: 用例索引
            actual_result: 实际结果
            status: 执行状态
            
        Returns:
            是否成功
        """
        if 0 <= case_index < len(self.cases):
            self.cases[case_index]["实际结果"] = actual_result
            self.cases[case_index]["状态"] = status
            self.cases[case_index]["执行时间"] = self.data_manager.get_timestamp()
            self._save()
            return True
        return False
