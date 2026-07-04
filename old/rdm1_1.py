# 2026-6-30
# 自定义随机数项和数量
import random

def generate_from_range(quantity, range_list):
    """
    传入一个包含最小值和最大值的列表，生成随机数。
    
    参数:
        quantity: 生成几个随机数
        range_list: 包含 随机数字 的列表或元组
    """
    return [random.choice(range_list) for _ in range(quantity)]

# 把范围写在列表里，传入函数


def main():
    my_range = [int(x) for x in input("请选择随机数种类(空格分隔):").split(' ')]
    count = int(input("请输入随机总数:"))

    return generate_from_range(count, my_range)


if __name__ == "__main__":
    print(main())