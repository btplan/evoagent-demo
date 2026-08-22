# review_sample.py —— EvoAgent 重新测试样本：故意植入两类错误
#
# 类型一：安全漏洞（命令注入）
# 类型二：逻辑错误（判断条件写反）

import subprocess


# ============ 类型一：安全漏洞 ============

def backup(directory):
    # BUG：shell=True + 拼接用户输入 = 命令注入
    subprocess.run("tar -czf backup.tgz " + directory, shell=True)


# ============ 类型二：逻辑错误 ============

def grade(score):
    # BUG：判断写反了 —— 高分(>=90)应该判"优秀"，这里低分反而判优秀
    if score < 90:
        return "优秀"
    return "及格"
