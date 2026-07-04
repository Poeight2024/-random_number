import random
import store as st

'''
随机数100个1-7
！可写入文档
！！相邻不重复
'''


# 不与前一个数字重复的100个随机数
def func():
    rst = [1]
    b = 1
    t = 1
    while t <= 99: 
        a = random.randint(1, 7)  
        if a != b:
            rst.append(a)
        else:
            continue
        b = a
        t += 1
    return rst

def func_custom(quantity, random_list):
    rst = [1]
    rst[0] = random_list[0]
    b = 1
    t = 1
    count = quantity - 1
    while t <= count:
        a = random.choice(random_list)
        if a != b:
            rst.append(a)
        else:
            continue
        b = a
        t += 1
    return rst



def main():

    # 1st功能介绍
    while True:
        print('=' * 50)
        print("欢迎使用随机数生成器~")
        print('=' * 50)
        print("功能介绍：")
        print("-" * 50)
        print("功能1：\n快捷生成100个1-7的随机数")
        print("-" * 50)
        print("功能2：\n自定义生成随机数量和随机数项的随机数组")
        print('=' * 50)
        choice = (input("请选择功能(1/2)：")).strip()
        print('=' * 50)
        break

    # 2nd功能选择 并存储结果为num_list
    while True:

        # 1.选择自定义条件（2个分支语句）
        if choice == '2':

            while True:# 1.选择随机数量 并判断输入数量的有效性

                quantity = int(input("请选择随机数个数:").strip())

                if type(quantity) == int:
                    quantity = int(quantity)
                    break

                else: # 无效：重新输入
                    print('=' * 50)
                    print("请按提示输入合法字符")
                    print('=' * 50)
                    continue

            # 2.选择随机数的数列 生成列表
            while True: # 输入随机数项类，数据类型是一个字符串
                a = input("请选择随机数种类(空格分隔):").strip().split(' ')
                random_list = []
                if len(a) == 1: # 排除无法遍历 的异常情况
                    print("重新输入")
                    continue
                else:
                    break
            for i in a: # 生成列表
                random_list.append(i)

            # 生成结果数列    
            num_list = func_custom(quantity, random_list)
            break

        # 2.选择快捷打印
        elif choice == '1':
            num_list = func()
            break

        # 3.用户输入非选项 重载代码
        else: # 输入无效，重载
            print("请按提示输入合法字符")
            print('=' * 50)
            continue
        
    # 3rd打印结果
    print(f"你生成的随机数是：{num_list}")

    # 4th保存文件
    st.main(num_list)
    print('=' * 50)

    # 是否继续生成(按y键自动)
    print('=' * 50)
    result = input("按回车键重载程序，输入q可结束程序").lower().strip()
    if result != 'q':
        main()

if __name__ =="__main__":
    main()