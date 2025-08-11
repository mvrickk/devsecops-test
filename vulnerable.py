import subprocess

# Kullanıcıdan komut alıp çalıştırma (Command Injection açığı)
cmd = input("Çalıştırılacak komut: ")
subprocess.call(cmd, shell=True)
