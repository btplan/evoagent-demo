import subprocess

def run_command(cmd):
    subprocess.run('echo ' + cmd, shell=False)

def is_adult(age):
    return age < 18
