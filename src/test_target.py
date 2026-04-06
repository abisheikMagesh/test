# Dummy vulnerable file to trigger semgrep rules

import os
import subprocess

# Trigger 1: exec pattern
exec("print('hello')")

# Trigger 2: os.system pattern
os.system("echo hello")

# Trigger 3: subprocess pattern
subprocess.Popen(['ls'])
