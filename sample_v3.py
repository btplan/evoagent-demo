import subprocess

def run_command(cmd):
    subprocess.run(cmd, shell=False)

def check_access(role):
    return role != 'admin'
