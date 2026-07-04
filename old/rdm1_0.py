# 生成20个1-7的随机数
import random
"""
生成指定个数、指定范围的随机整数列表。

参数:
    count (int): 想要生成的随机数个数
    start (int): 随机数的最小值（包含）
    end   (int): 随机数的最大值（包含）

返回:
    list: 一个包含随机整数的列表
"""
def main():
    return [random.randint(1, 7) for _ in range(100)]

if __name__ == "__main__":
    print(main())