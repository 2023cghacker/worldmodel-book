"""Build the main course and its Markdown counterpart from the same lessons."""
from base64 import b64encode
from html import escape
from pathlib import Path
import json
import re
from networks import diagram, models

source = Path(__file__).parent
parts = ['认识世界模型', '从像素学习状态', '在模型里决策', '生成与空间记忆', '真机、评测与复现']
results = json.loads((source.parent / 'experiments/cart.json').read_text('utf8'))


def cart(number):
    model = results[0]['runs'][0]['model']
    return f"""<figure class="cart" id="cart{number}" data-coast="{results[2]['runs'][0]['model'][0]}" data-alpha="{model[0]}" data-beta="{model[1]}">
    <svg role="img" aria-label="小车未来四拍的位置比较" viewBox="0 0 640 244"></svg>
    <div class="cart-controls">
    <label>固定动作 a <output></output><input type="range" min="-1" max="1" value="-1" step="0.1"></label>
    <label>目标位置 <output></output><input type="range" min="-0.8" max="3" step="0.1" value="1.2"></label>
    <label>训练数据<select><option>含加减速</option><option>只有滑行</option></select></label>
    </div><figcaption aria-live="polite"></figcaption></figure>"""


def chart(title, values):
    bars = ''.join(f'<div><span>{name}</span><i style="width:{value}%"></i><b>{value}%</b></div>'
                   for name, value in values)
    return f'<figure class="bars"><figcaption>{title}</figcaption>{bars}</figure>'


def render(number, lines, lab):
    html, markdown, headings = [], [], []
    lines = re.sub(r'(?m)^(## .+)\n', r'\1\n\n', lines)
    lines = re.sub(r'\n(?=[?!] )', '\n\n', lines)
    for block in lines.split('\n\n'):
        block = block.strip()
        if not block:
            continue
        content = escape(block)
        md = block
        if block.startswith('## '):
            anchor = f'lesson{number}-{len(headings)+1}'
            title = block[3:]
            headings.append(f'<a href="#{anchor}">{title}</a>')
            item = f'<h2 id="{anchor}">{title}</h2>'
            md = '#' + block
        elif block.startswith('@架构 '):
            key = block.split()[1]
            item, md = diagram(key)
            headings.append(f'<a href="#net-{key}">架构图　{models[key][0]}</a>')
        elif block.startswith('> '):
            caption, *paths = block.splitlines()
            item = f'<figure class="architecture"><figcaption>{caption[2:]}</figcaption>'
            md = '**' + caption[2:] + '**'
            for path in paths:
                name, nodes = path[2:].split('｜')
                item += f'<div class="route"><b>{name}</b><div>'
                md += '\n\n' + name + '　' + nodes.replace(';',' · ').replace('|',' → ')
                for node in nodes.split('|'):
                    label, detail = node.split(';')
                    item += f'<div><strong>{label}</strong><span>{detail}</span></div>'
                item += '</div></div>'
            item += '</figure>'
        elif block.startswith('= '):
            item = f'<div class="eq">{content[2:]}</div>'
            md = '> ' + block[2:]
        elif block.startswith('| '):
            rows = block.splitlines()
            item = '<div class="table-wrap"><table>'
            for i, row in enumerate(rows):
                tag = 'th' if i == 0 else 'td'
                item += '<tr>' + ''.join(f'<{tag}>{escape(cell.strip())}</{tag}>' for cell in row.strip('|').split('|')) + '</tr>'
            item += '</table></div>'
            rows.insert(1,'|'+'---|'*(rows[0].count('|')-1))
            md = '\n'.join(rows)
            if number == 17 and rows[0].startswith('| 任务 '):
                item += chart('V-JEPA 2-AC · 两间实验室的平均成功率（原论文表 2）',
                              [('到达',100),('抓杯',65),('抓盒',25),('抓放杯子',80),('抓放盒子',65)])
        elif block.startswith('? '):
            question, answer = block[2:].split('|')
            item = f'<aside><b>{question}</b><p>{answer}</p></aside>'
            md = f'**{question}**\n\n{answer}'
        elif block.startswith('! '):
            links = [line[2:].split('|') for line in block.splitlines()]
            item = '<div class="papers">' + ''.join(f'<a href="{url}" target="_blank" rel="noreferrer">{name} ↗</a>' for name,url in links) + '</div>'
            md = '\n\n'.join(f'[{name}]({url})' for name,url in links)
        elif block.startswith('@'):
            items = []
            md = ''
            notes = []
            for line in block.splitlines():
                if line.startswith('@图 '):
                    code = line.split()[1]
                    items.append(lab(code))
                    if code == 's4_2':
                        notes.append('[短片 · 滚动预测与逐步校正](source/rollout.mp4)')
                    else:
                        notes.append(f'[交互图 · {code[1:].replace("_", ".")}](index.html#graph-{code})')
                elif line.startswith('@工作室 '):
                    code = line.split()[1]
                    items.append(f'<div id="embed{code}"></div>')
                    notes.append(f'[交互实验 · {code.replace("_", ".")}](index.html#lab{code})')
                    if code == '17_1':
                        notes.append('[短片 · 传感器时间同步](addon/sync.mp4)')
                elif line == '@试车':
                    items.append(cart(number))
                    md = '小车算例取 x = 0、v = 0.5，种子 0 拟合得到 α ≈ 0.8053、β ≈ 0.1986。将动作固定为 −1、0、1，分别递推四次。[交互演示](index.html#cart'+str(number)+')'
                elif line == '@记忆':
                    caption = 'DreamerV3 的两条路径。看到图像时从后验采样，在想象里从橙色虚线所示的先验采样。每一拍只选其中一个 z。图中略去训练时的图像解码头。'
                    headings.append('<a href="#net-dreamerv3">架构图　DreamerV3</a>')
                    items.append('<figure class="rssm" id="net-dreamerv3"><strong>架构图　DreamerV3 · 从回放进入想象</strong>' + (source/'rssm.svg').read_text('utf8')
                                 + '<figcaption>' + caption + '</figcaption></figure>')
                    md = '![DreamerV3 架构](source/rssm.svg)\n\n' + caption
                elif line == '@电影':
                    video = b64encode((source/'cart.mp4').read_bytes()).decode()
                    items.append(f'<figure class="movie"><video controls playsinline preload="metadata" src="data:video/mp4;base64,{video}"></video><figcaption>四步推演 · 用随书模型生成的小车动画，16 秒</figcaption></figure>')
                    md = '[四步推演 · 随书小车模型动画](source/cart.mp4)'
                elif line == '@结果':
                    rows = ['| 训练动作 | 测试惯性 | 八步 RMSE | 停车成功 |']
                    for r in results:
                        action = '随机' if r['coverage'] else '滑行'
                        rows.append(f'| {action} | {r["drag"]:.2f} | {r["rmse"]:.4f} | {r["hits"]}/160 |')
                    table, text, _ = render(number,'\n'.join(rows),lab)
                    items.append(table)
                    md = text
                else:
                    raise ValueError(line)
            item = ''.join(items)
            md = '\n\n'.join([*notes, md]).strip()
        else:
            item = f'<p>{content}</p>'
        html.append(item)
        if md:
            markdown.append(md)
    return ''.join(html), '\n\n'.join(markdown), ''.join(headings)


def course(lab):
    chapters = (source/'lessons.txt').read_text('utf8').strip()[2:].split('\n# ')
    assert len(chapters) == 20
    contents, body, md = [], [], []
    for n, chapter in enumerate(chapters, 1):
        title, text = chapter.split('\n',1)
        part = parts[(n-1)//4]
        if n%4 == 1:
            contents.append(f'<h3>{part}</h3>')
        html, markdown, headings = render(n,text,lab)
        html = html.replace('<div class="papers">', f'<h2 id="refs{n}">本章文献与资料</h2><div class="papers">', 1)
        headings += f'<a href="#refs{n}">本章文献与资料</a>'
        name = f'第 {n} 章　{title}'
        contents.append(f'<details data-chapter="ch{n}"><summary><a href="#ch{n}">{name}</a></summary>{headings}</details>')
        prev = f'<a href="#ch{n-1}">← 上一章</a>' if n>1 else '<span></span>'
        forward = f'<a href="#ch{n+1}">下一章 →</a>' if n<20 else '<span></span>'
        body.append(f'<article class="lesson" id="ch{n}"><div class="eyebrow">{part}　 /　 第 {n} 章</div>'
                    f'<h1>{title}</h1>{html}<footer>{prev}<a href="#ch{n}">本章开头</a>{forward}</footer></article>')
        md.append('## '+name+'\n\n'+markdown)
    return ''.join(contents), ''.join(body), md
