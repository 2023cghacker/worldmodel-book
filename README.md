# 世界模型原理与方法

**一辆向右滑行的小车，现在反向施力，四拍后会停在哪里？**

打开第一章，拖动动作滑块，再把训练数据换成「只有滑行」。三条原本不同的轨迹会重合。读到第二十章，你可以自己训练这台预测器，找出它为何看不出动作的区别。

[阅读全书 PDF](世界模型原理与方法.pdf)　·　[阅读 Markdown](世界模型原理与方法.md)　·　[下载离线交互版](https://github.com/2023cghacker/worldmodel-book/raw/refs/heads/main/index.html)

下载 `index.html` 后用浏览器打开。左右方向键可以翻章。图表、实验和三段短片随正文出现，拖动滑块可以改变推演过程。文献与作者演示链接需要联网。

## 二十章怎么读

| 篇 | 贯穿的问题 | 方法与证据 |
| --- | --- | --- |
| 1–4　认识世界模型 | 换一个动作，未来会怎样？ | World Models、Genie、PETS、MBPO，比较动作覆盖、概率校准和滚动误差 |
| 5–8　从像素学习状态 | 遮挡之后还能追踪物体吗？ | PlaNet、VAE、MDN-RNN、DINO-WM、V-JEPA 2，从观测推断状态、预测特征 |
| 9–12　在模型里决策 | 怎样给一条尚未走过的路线打分？ | TD-MPC、DreamerV3、Dreamer 4、MuZero，比较价值估计、想象训练和树搜索 |
| 13–16　生成与空间记忆 | 压缩之后还记得哪些细节？ | IRIS、CompACT、DIAMOND、Genie、WorldScore，观察生成成本、可控性和空间一致性 |
| 17–20　真机、评测与复现 | 怎样从模型分数走到任务验收？ | V-JEPA 2-AC、Waymo、WorldArena，核对真机试验、场景偏移与配对评测 |

正文之后收录二十章配套讲义、习题与解答。网页版每章末尾可直接进入对应推导。

## 复现随书实验

使用 Python 3.10 或更新版本，在仓库根目录运行。

```bash
python experiments/cart.py
```

[训练程序](experiments/cart.py)用最小二乘拟合小车动力学，再逐步规划。五个训练种子各自使用 32 个独立测试起点。表中是本书的线性模拟实验，逐试验数据见 [cart.json](experiments/cart.json)。

| 训练集 | 测试惯性系数 | 八步位置 RMSE | 十二拍停车成功 |
| --- | ---: | ---: | ---: |
| 含加减速 | 0.80 | 0.0097 | 89/160 |
| 含加减速 | 0.95 | 0.8246 | 74/160 |
| 只有滑行 | 0.80 | 1.4065 | 0/160 |
| 只有滑行 | 0.95 | 2.0683 | 2/160 |

第 17 章的真实机器人数据引自 [V-JEPA 2 论文表 2、表 3](https://arxiv.org/html/2506.09985v1)。设备实训部分给出采集、回放、动作对齐和闭环验收步骤。

配套讲义另含[走廊算例](experiments/corridor.py)、[数值复核](experiments/checks.py)与[重力消融](experiments/chapter20.py)。对应输出见 [verified.txt](experiments/verified.txt) 和 [results.csv](experiments/results.csv)。

## 构建教材

正文位于 [lessons.txt](source/lessons.txt)，配套讲义位于 [master.json](source/master.json)。网页和 Markdown 共用正文。PDF 从网页版排印，保留架构图与交互图的默认状态。

在装有 Microsoft Edge 和中文字体的 Windows 环境中执行以下命令。

```bash
python -m pip install playwright
python source/web.py
python source/print_book.py
```

若更新小车实验数据，可用 `python -m pip install Pillow imageio-ffmpeg` 安装视频生成依赖，再运行 `python source/cart_film.py`，最后重新构建教材。视频使用拟合模型的轨迹生成。

项目沿革见 [Stock 的配套讲义与算例](https://github.com/2023cghacker/worldmodel-book/commit/2203e9a)和 [Kaven 的交互实验与短片](https://github.com/2023cghacker/worldmodel-book/commit/1656908)。
