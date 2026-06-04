import sys
sys.path.insert(0, 'd:/my_project/src')

from modules.zenao_manager import ZenaoManager
print(f"ZenaoManager file: {ZenaoManager.__module__}")
print(f"Has update_requirement: {hasattr(ZenaoManager, 'update_requirement')}")

# 检查实例
zm = ZenaoManager()
print(f"Instance has update_requirement: {hasattr(zm, 'update_requirement')}")
