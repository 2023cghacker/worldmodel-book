# 世界模型原理与方法

五篇二十章，108 节，145 道习题与解答。

[PDF 全书](世界模型原理与方法.pdf) · [Markdown 书稿](世界模型原理与方法.md) · [网页版入口](index.html)

下载后用浏览器打开 index.html 即可离线阅读。目录可跳到任一章、节和习题。正文中的图示和短片可以按需展开。PDF 适合打印和批注，Markdown 适合审阅文字。

## 第 4—8 章走廊算例

在 experiments 目录运行 python corridor.py。程序仅依赖标准库。第 4 章从甲出发枚举路径，第 5 章改用初始概率 0.4 和 0.6 并加入灯色。后续各章在同一数据上计算变分下界、路径重加权与状态聚合。第 8 章的侧门动作是改变动作集合后的对照。

## 第 9—20 章数值复核

在 experiments 目录执行 python checks.py，逐行结果见 verified.txt。使用 Python 3.10 或更新版本。

|章节|验证内容|
|---|---|
|9—12|维修成本临界点、规划视域、策略导数、有限步回报与根节点排序|
|13—16|码本反向更新、混合方差、条件互信息、三视图投影|
|17—20|双相机回归、反馈延迟、仓库聚类标准误与全部 256 组训练测试噪声|

所有数值来自书中给定的教学模型。调整参数后，应同时推导新的参考值。第 11 章与第 12 章仅用有限状态模型检验算法中的具体计算。

## 第 20 章实验

在 experiments 目录运行 python chapter20.py。results.csv 为随书示例结果。

## 重新排版

在 Windows 使用 Python 3.10 或更高版本，字体文件名见 source/press.py。进入解压目录，执行

    python -m pip install reportlab pypdf
    python source/finish.py 12.25 20.4
    python source/web.py

source/master.json 是正文数据，fig.json 为纸面插图数据。排版程序生成 PDF 和 positions.json，网页程序生成单文件网页及 Markdown。编辑正文请先备份，重排后请复核目录页数及图文位置。
