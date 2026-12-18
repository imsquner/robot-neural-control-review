# 神经网络在机器人智能控制中的应用与研究进展

《自动控制原理下》文献阅读报告 · 第五版联合审查稿

[阅读完整 PDF](report/main.pdf) · [浏览 LaTeX 源码](report/) · [下载源码压缩包](LaTeX源码.zip)

五篇论文中的神经网络分别在算什么？从网络输出到电机力矩、驱动速度或车辆转向指令之间，还需要哪些模型、反馈信息和约束？这份报告沿着这两个问题比较五种控制方案，并用一个 ROS 2 移动操作项目讨论导航与抓取之间的衔接。

## 阅读导航

| PDF 页码 | 内容 | 源文件 |
| --- | --- | --- |
| 3–10 | 摘要、选文依据及五篇文献的建模与控制律 | [主文档](report/main.tex) · [文献梳理](report/studies.tex) |
| 11–20 | 反馈控制、状态观测、性能评价以及 Diffusion Policy 和 OpenVLA 对比 | [论文评述](report/discussion.tex) |
| 21–27 | 相机与机械臂坐标变换、停车控制、导航交接和耗时估计 | [总结与体会](report/reflection.tex) |
| 28 | 参考文献及项目代码定位 | [文献与链接](report/references.tex) |

第三章的 18 次导航记录来自 [AIC ROS 2 项目](https://github.com/imsquner/aic-ros2-mobile-manipulation/tree/85e837e2689c7d1bb8a8eef9d2b2ec776a971ecb)。改变距离下限后重新统计的是同一批终点，不是重新运行的抓取实验，也不代表抓取成功率。

## 编译

需要 Python 3、XeLaTeX、ctex、TikZ 等宏包，以及 Times New Roman、SimSun、SimHei 字体。在仓库根目录运行：

```bash
python report/build.py
```

脚本在目录和交叉引用稳定后生成 `report/main.pdf` 和 `LaTeX源码.zip`。三幅图均由 [TikZ 源码](report/graphics.tex) 绘制，无需额外图片。公开版封面不填写个人信息，原始论文请通过参考文献链接访问。
