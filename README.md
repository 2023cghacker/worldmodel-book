# 世界模型原理与方法

**赛车只看眼前这张照片，怎么知道该往哪边打方向？**

第一章从 Ha 与 Schmidhuber 的 World Models 讲起。沿右列读出控制动作，再沿底边向左追踪下一帧的预测。橙色回路把记忆带到下一拍。

![World Models 赛车智能体架构](source/figures/world.svg)

[阅读全书 PDF](世界模型原理与方法.pdf)　·　[阅读 Markdown](世界模型原理与方法.md)　·　[下载离线交互版](https://github.com/2023cghacker/worldmodel-book/raw/refs/heads/main/index.html)

下载 `index.html` 后用浏览器打开。左右方向键翻章，15 张模型架构图、26 个交互图表和 3 段教学短片随正文出现。带编号的图解标题可以高亮相应路径。文献与作者演示链接需要联网。

## 从图读模型

| 问题 | 架构图 | 章节 |
| --- | --- | --- |
| 怎样描述未来的不确定性？ | [PETS](source/figures/pets.svg) · [MBPO](source/figures/mbpo.svg) | 3、4 |
| 如何在看不到下一帧时继续规划？ | [RSSM](source/figures/rssm.svg) · [PlaNet](source/figures/planet.svg) · [DINO-WM](source/figures/dino.svg) | 5、7、8 |
| 谁负责选动作？ | [TD-MPC](source/figures/tdmpc.svg) · [DreamerV3](source/rssm.svg) · [Dreamer 4](source/figures/dreamer4.svg) · [MuZero](source/figures/muzero.svg) | 10–12 |
| 如何生成可控的下一帧？ | [IRIS](source/figures/iris.svg) · [CompACT](source/figures/compact.svg) · [DIAMOND](source/figures/diamond.svg) · [Genie](source/figures/genie.svg) | 13–15 |
| 如何从一张目标图决定机械臂动作？ | [V-JEPA 2-AC](source/figures/vjepa.svg) | 17 |

## 二十章怎么读

| 篇 | 贯穿的问题 | 方法与证据 |
| --- | --- | --- |
| 1–4　认识世界模型 | 换一个动作，未来会怎样？ | World Models、Genie、PETS、MBPO，比较动作覆盖、概率校准和滚动误差 |
| 5–8　从像素学习状态 | 遮挡之后还能追踪物体吗？ | PlaNet、VAE、MDN-RNN、DINO-WM、V-JEPA 2，从观测推断状态、预测特征 |
| 9–12　在模型里决策 | 怎样给一条尚未走过的路线打分？ | TD-MPC、DreamerV3、Dreamer 4、MuZero，比较价值估计、想象训练和树搜索 |
| 13–16　生成与空间记忆 | 压缩之后还记得哪些细节？ | IRIS、CompACT、DIAMOND、Genie、WorldScore，观察生成成本、可控性和空间一致性 |
| 17–20　真机、评测与复现 | 怎样从模型分数走到任务验收？ | V-JEPA 2-AC、Waymo、WorldArena，核对真机试验、场景偏移与配对评测 |

每章沿着模型的数据流展开，配有可手算的例子、实验对照和原始文献。网页版可从页眉直达本章资料。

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

第 4–6 章的[走廊算例](experiments/corridor.py)、第 9–20 章的[数值复核](experiments/checks.py)与第 20 章的[重力消融](experiments/chapter20.py)均可用标准库运行。对应输出见 [verified.txt](experiments/verified.txt) 和 [results.csv](experiments/results.csv)。

## 构建教材

各章正文位于 [lessons.txt](source/lessons.txt)。网页和 Markdown 共用正文。PDF 从网页版排印，保留架构图与交互图的默认状态。

在装有 Microsoft Edge 和中文字体的 Windows 环境中执行以下命令。

```bash
python -m pip install playwright
python source/web.py
python source/print_book.py
```

若更新小车实验数据，可用 `python -m pip install Pillow imageio-ffmpeg` 安装视频生成依赖，再运行 `python source/cart_film.py`，最后重新构建教材。视频使用拟合模型的轨迹生成。

架构图依据各章所列论文重新绘制。图中省略了部分模块的内部层和训练支路。修改 [networks.py](source/networks.py) 后重新构建，可同步更新网页与 Markdown 的图。
