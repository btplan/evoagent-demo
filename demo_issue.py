import subprocess

def deploy(cmd):
    subprocess.run(cmd, shell=False)

def calculate(data):
    return eval(data)
SECRET_KEY = 'sk-demo-1234567890'
