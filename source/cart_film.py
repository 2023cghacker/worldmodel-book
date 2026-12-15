"""Animate the fitted dynamics, using the same seed as chapter 1."""
import json
from pathlib import Path

import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parent
runs = json.loads((root.parent / 'experiments/cart.json').read_text('utf8'))
alpha, beta = runs[0]['runs'][0]['model']
fonts = {size: ImageFont.truetype('C:/Windows/Fonts/msyh.ttc', size) for size in (21, 25, 33)}
green, rust, ink = '#006f65', '#ba502a', '#183a38'
writer = imageio_ffmpeg.write_frames(str(root / 'cart.mp4'), (960, 540), fps=24,
                                     codec='libx264', quality=8, macro_block_size=1)
writer.send(None)
for frame in range(384):
    t = frame / 24
    image = Image.new('RGB', (960, 540), '#f4f7f2')
    draw = ImageDraw.Draw(image)
    draw.text((46, 36), '同一个起点，三种动作', ink, font=fonts[33])
    draw.text((46, 98), '拟合模型推演   /   初速度 0.5   /   每条路线重复同一动作', green, font=fonts[21])
    step = min(4, max(0, (t - 2) / 2))
    for row, (a, title, color) in enumerate([(-1,'反向推',rust),(0,'滑行',ink),(1,'向前推',green)]):
        y = 190 + row * 95
        draw.text((46, y-18), title, color, font=fonts[25])
        draw.line((180, y+17, 870, y+17), '#bbcbc8', 2)
        x, v = 380, .5
        for i in range(4):
            v = alpha * v + beta * a
            if step > i:
                draw.ellipse((x-4,y-4,x+4,y+4),fill=color)
                x += 155 * v * min(1,step-i)
        draw.rounded_rectangle((x-28,y-15,x+28,y+8),7,color)
        for u in (x-16,x+16):
            draw.ellipse((u-7,y+3,u+7,y+17),ink)
    draw.rectangle((0,450,960,540),ink)
    messages = ['从同一画面出发，保留向右的初速度。','注意最上方的小车。反向施力后，它仍短暂向右滑。','每一拍把预测的速度送回下一拍。','四拍后，小车分开了。要选动作，还需要给定目标。']
    draw.text((46,478),messages[0 if t<2 else 1 if t<6 else 2 if t<10 else 3],'white',font=fonts[25])
    writer.send(image.tobytes())
writer.close()
