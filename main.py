import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams

from matplotlib import pyplot as plt
import matplotlib
a=sorted([f.name for f in matplotlib.font_manager.fontManager.ttflist])

for i in a:
    print(i)


# 设置字体为支持中文的黑体
rcParams['font.sans-serif'] = ['STHeiti']
rcParams['axes.unicode_minus'] = False

# 概率范围 (避免log(0)，从很小的正数开始)
p = np.linspace(1e-4, 1, 1000)

# 信息量公式 I(p) = -log2(p)
I = -np.log2(p)

# 特殊点
special_probs = [1/2, 1/4, 1/8]
special_I = [-np.log2(x) for x in special_probs]

# 绘图
plt.figure(figsize=(8, 6))
plt.plot(p, I, label=r'$I(p)=-\log_2(p)$')
plt.scatter(special_probs, special_I, color='red', zorder=5)

# 标注特殊点
for x, y in zip(special_probs, special_I):
    plt.text(x, y+0.2, f'({x:.3f}, {y:.1f})', ha='center', fontsize=10)

plt.xlabel('概率 p')
plt.ylabel('信息量 I(p)')
plt.title('信息量随概率的变化曲线')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()
