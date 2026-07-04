import uniq_name as u
import info as i


def save_to_desktop(data_list, filename, separator=' '):
    """将列表保存到桌面的文本文件"""
    desktop = i.desktop
    file_path = desktop / filename
    
    with open(file_path, 'w', encoding='utf-8') as f:
            f.write(separator.join(str(i) for i in data_list))
    
    print(f"已保存到：{file_path}")
    print("=" * 50)

def main(my_list):
    print('=' * 50)

    # 1.选择是否保存
    while True:
        choice = input("是否保存文件(y/n)?").strip().lower()

        if choice == 'y': # 保存

            # 选择自定义保存或快捷保存
            while True: # 选择自定义保存或快捷保存
                print('=' * 50)
                print("功能介绍：")
                print('=' * 50)
                print("功能1：\n快捷保存")
                print("-" * 50)
                print("功能2：\n自定义保存")
                print('=' * 50)
                c = (input("请选择功能(1/2)：")).strip()
                print('=' * 50)

                # 根据输入判断； 快捷保存和自定义保存的分支语句
                if c == '1': # 1.快捷保存
                    save_to_desktop(my_list,u.get_unique_filename())
                    break

                elif c == '2': # 2.自定义保存
                    # 1. 选择文件名
                    my_name = input("请输入文件名：").strip() + ".txt"
                    print('=' * 50)

                    # 2. 选择分隔符 并保存
                    while True:
                        my_separator = input("(分割符：1.无2.空格3.冒号)\n选择:").strip()
                        if my_separator == '1':
                            save_to_desktop(my_list, u.get_unique_filename(my_name), '')
                            break
                        elif my_separator == '2':
                            save_to_desktop(my_list, u.get_unique_filename(my_name), ' ')
                            break
                        elif my_separator == '3':
                            save_to_desktop(my_list, u.get_unique_filename(my_name), ':')
                            break
                        else:
                            print("请输入1,2or3")
                            print('=' * 50)
                            continue # 选择分隔符# 2.自定义保存的程序
                    break

                else:# 3.输入无效重新输入
                    print("输入无效，重新输入")
                    continue

            break  

        elif choice == 'n': # 不保存
            break

        else:
            print('=' * 50)
            print("请按规定输入合法字符")
            continue

if __name__ == "__main__": # test
    main([1,2,3,4,5,6,7,8,9])