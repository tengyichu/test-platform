Set WshShell = CreateObject("WScript.Shell")
WshShell.CurrentDirectory = "d:\my_project"
WshShell.Run "d:\my_project\.venv\Scripts\python.exe -m streamlit run d:\my_project\src\app.py", 0
Set WshShell = Nothing
