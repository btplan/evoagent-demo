# bug_sample.py —— 验证用：故意植入两类错误
#
# 类型一：安全漏洞（命令注入）
# 类型二：逻辑错误（判断条件写反）

import subprocess


# ============ 类型一：安全漏洞 ============

def run_command(cmd):
    # BUG：shell=True + 拼接用户输入 = 命令注入
    subprocess.run("echo " + cmd, shell=True)


# ============ 类型二：逻辑错误 ============

def is_adult(age):
    # BUG：成年人应返回 age >= 18，这里写反了
    return age < 18
