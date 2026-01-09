import os
import subprocess

def pyarmor_gen_obfuscate(output_dir="dist", entry="main.py", src_dir="src"):
    """
    执行类似于 `pyarmor gen -O dist main.py src` 的混淆命令
    """
    cmd = ["pyarmor", "gen", "-O", output_dir, entry, src_dir]
    print("执行命令:", " ".join(cmd))
    subprocess.run(cmd, check=True)

if __name__ == "__main__":
    pyarmor_gen_obfuscate()
