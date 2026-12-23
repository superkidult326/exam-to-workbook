"""Generate original practice questions and matching crop coordinates."""
import json
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont

pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'))
rows = []
canvas = Canvas('sample.pdf', pagesize=(595,842))
for page in range(1,3):
    canvas.setFont('STSong-Light',17)
    canvas.drawString(50,800,'自编数学练习   第 %d 页'%page)
    canvas.setFont('STSong-Light',13)
    for index in range(6):
        top = 70 + 120*index
        num = 6*(page-1)+index+1
        first = num <= 4
        topic = '比较大小' if first else '两位数加法'
        prompt = f'在括号里填上大于、小于或等于号。   {num*9}（     ）{25-num}' if first else f'计算 {num+15} + {num+29}，写出计算过程。'
        canvas.drawString(52,842-top-22,f'{num}.  '+prompt)
        rows.append(dict(unit='第一单元  数与运算',topic=topic,paper='自编练习',ref=str(num),
                         file='sample.pdf',parts=[[page,45,top,545,top+78]],mode='card' if first else 'paper'))
    canvas.showPage()
canvas.save()
Path('sample.json').write_text(json.dumps(dict(title='数学复习习题册',questions=rows),
                                         ensure_ascii=False,indent=2),encoding='utf-8')
