import os
import time

def delete_file(file_path):
    for i in range(10):
        try:
            os.remove(file_path)
            print(f"文件 {file_path} 删除成功")
            return
        except Exception as e:
            print(f"第 {i+1} 次尝试删除文件失败: {e}")
            time.sleep(1)
    print("无法删除文件")

if __name__ == "__main__":
    delete_file("f:\\AI深度研究工具\\dist\\AI深度研究工具.exe")