import subprocess
import os

project_path = os.getcwd()

cmd1 = f'cd /d "{project_path}" && python main.py'
cmd2 = f'cd /d "{project_path}" && npm start'

subprocess.run([
    "wt",
    "new-tab", "cmd", "/k", cmd1,
    ";",
    "split-pane", "-H", "cmd", "/k", cmd2
])