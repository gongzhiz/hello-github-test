import numpy as np
import matplotlib.pyplot as plt

# 生成测试数据
x = np.linspace(0, 10, 100)
y = np.sin(x)

# 绘制图形
plt.plot(x, y, label='Sine Wave', color='blue')
plt.title('My First GitHub Project')
plt.legend()
plt.show()

print("恭喜！代码运行成功！")
