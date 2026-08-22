import subprocess

def backup(directory):
    subprocess.run('tar -czf backup.tgz ' + directory, shell=False)

def grade(score):
    if score < 90:
        return '优秀'
    return '及格'
