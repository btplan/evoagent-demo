# sample_v3.py —— EvoAgent 测试样本：两类错误
import subprocess


def run_command(cmd):
    # ① 安全漏洞：shell=True 命令注入
    subprocess.run(cmd, shell=True)


def check_access(role):
    # ② 逻辑错误：判断写反（仅 admin 允许，这里非 admin 也放行）
    return role != "admin"
