# sample_v2.py —— EvoAgent 重新测试样本：两类错误
import subprocess


def run_backup(src):
    # ① 安全漏洞：shell=True 命令注入
    subprocess.run("tar -czf out.tgz " + src, shell=True)


def is_eligible(age, min_age):
    # ② 逻辑错误：条件写反（应 age >= min_age）
    return age < min_age
