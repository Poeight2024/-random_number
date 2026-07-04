from pathlib import Path
import info as i


def get_unique_filename(base_name = "output.txt"):
    """如果文件已存在，自动加编号"""
    file_path = i.desktop / base_name
    
    if not file_path.exists():
        return base_name
    
    # 分离文件名和扩展名
    stem = file_path.stem      # 文件名（不含扩展名）
    suffix = file_path.suffix  # 扩展名（如 .txt）
    
    counter = 1
    while True:
        new_name = f"{stem}({counter}){suffix}"
        new_path = i.desktop / new_name
        if not new_path.exists():
            return new_name
        counter += 1

if __name__ == "__main__":
    print(get_unique_filename())