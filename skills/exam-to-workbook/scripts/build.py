"""Build an A4 workbook from an ordered, reviewed crop manifest."""
import argparse
import json
from collections import defaultdict
from itertools import groupby
from pathlib import Path
from tempfile import TemporaryDirectory

import pypdfium2 as pdf
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfgen.canvas import Canvas

FONT = 'STSong-Light'
pdfmetrics.registerFont(UnicodeCIDFont(FONT))
WIDTH, HEIGHT = A4
LEFT, RIGHT = 42, WIDTH - 42
SPAN = RIGHT - LEFT
BLUE, INK, LIGHT = '#165681', '#192F41', '#EAF4FD'


def prepare(folder, rows):
    sources = {}
    seen, units, topics = set(), [], []
    if not rows:
        raise ValueError('题目清单为空')
    for number, row in enumerate(rows, 1):
        unit, topic = row['unit'], row['topic']
        if not unit or not topic or not row['parts'] or row['mode'] not in ('card', 'paper'):
            raise ValueError(f'检查第 {number} 条的单元、知识点、裁图和作答方式')
        for key, sequence in [(unit, units), ((unit, topic), topics)]:
            if not sequence or sequence[-1] != key:
                if key in sequence:
                    raise ValueError(f'同组题请连续排列 {key}')
                sequence.append(key)
        row.update(num=number, group=len(topics), pictures=[])
        source = (folder / row['file']).resolve()
        if source not in sources:
            sources[source] = pdf.PdfDocument(source)
        document = sources[source]
        for page, x, y, right, bottom in row['parts']:
            key = source, page, x, y, right, bottom
            if key in seen and not row.get('shared'):
                raise ValueError(f'裁图重复，请核对第 {number} 条')
            seen.add(key)
            if not 1 <= page <= len(document):
                raise ValueError(f'页码越界 {page}')
            sheet = document[page-1]
            w, h = sheet.get_size()
            if not (0 <= x < right <= w and 0 <= y < bottom <= h):
                raise ValueError(f'第 {number} 条裁剪范围超出页面 {w} × {h}')
            bitmap = sheet.render(scale=3, crop=(x, h-bottom, w-right, y))
            image = bitmap.to_pil().convert('RGB')
            width = min(SPAN, (right-x)*row.get('zoom', 1.12))
            row['pictures'].append((ImageReader(image), width, width*image.height/image.width))


class Book:
    def __init__(self, path):
        self.canvas = Canvas(str(path), pagesize=A4)
        self.page = 0
        self.y = 0

    def text(self, x, y, value, size=11, color=INK, center=False, limit=SPAN):
        value = str(value)
        while pdfmetrics.stringWidth(value, FONT, size) > limit:
            size -= .5
            if size < 7:
                raise ValueError(f'文字过长，请缩短或换行 {value}')
        self.canvas.setFont(FONT, size)
        self.canvas.setFillColor(color)
        draw = self.canvas.drawCentredString if center else self.canvas.drawString
        draw(x, y, value)

    def new(self):
        if self.page:
            self.canvas.showPage()
        self.page += 1
        self.y = HEIGHT-44
        self.text(WIDTH/2, 22, self.page, 10, BLUE, True)

    def space(self, height):
        if height > HEIGHT-86:
            raise ValueError('题组过高，请在完整小题间分段并保留共用材料')
        if self.y-height < 42:
            self.new()
            return True
        return False

    def banner(self, title):
        self.canvas.setFillColor(LIGHT)
        self.canvas.rect(LEFT, self.y-24, SPAN, 24, fill=1, stroke=0)
        self.text(LEFT+7, self.y-16, title, 12, BLUE, limit=SPAN-14)
        self.y -= 30

    def grid(self, lines):
        for label, cells in lines:
            x = LEFT
            for value, count in [(label, 0)] + cells:
                width = (SPAN-58)*count/10 if count else 58
                self.canvas.setFillColor(LIGHT if not count or label=='知识点' else '#FFFFFF')
                self.canvas.setStrokeColor('#91B5D2')
                self.canvas.setLineWidth(.5)
                self.canvas.rect(x, self.y-19, width, 19, fill=1)
                self.text(x+width/2, self.y-13, value, 9, BLUE, True, width-2)
                x += width
            self.y -= 19
        self.y -= 7

    def cards(self, rows):
        for start in range(0, len(rows), 10):
            batch = rows[start:start+10]
            if self.space(64):
                self.banner('答题卡（续）')
            groups = [(f'{key:02}',len(list(items))) for key,items in groupby(batch,lambda q:q['group'])]
            self.grid([('知识点', groups), ('题号', [(f"{q['num']:03}",1) for q in batch]),
                       ('答案', [('在原题作答' if q['mode']=='paper' else '',1) for q in batch])])

    def render(self, data, pages):
        rows = data['questions']
        self.new()
        self.text(WIDTH/2,self.y-18,data['title'],21,BLUE,True)
        self.y -= 50
        self.text(WIDTH/2,self.y,'班级 __________      姓名 __________',12,INK,True)
        self.y -= 18
        for unit, items in groupby(rows,lambda q:q['unit']):
            self.space(54)
            self.banner(unit)
            for group, questions in groupby(items,lambda q:q['group']):
                batch = list(questions)
                if self.space(23):
                    self.banner(unit+'（续）')
                self.text(LEFT+5,self.y-14,f"{group:02}   {batch[0]['topic']}",limit=SPAN-120)
                self.text(RIGHT-108,self.y-14,f'{len(batch)} 题',10)
                self.text(RIGHT-59,self.y-14,f'第 {pages.get(group,0)} 页',10)
                self.y -= 23
        actual = {}
        for unit, items in groupby(rows,lambda q:q['unit']):
            self.new()
            batch = list(items)
            self.banner(unit+'    答题卡')
            self.cards(batch)
            for group, items in groupby(batch,lambda q:q['group']):
                block = list(items)
                for index, q in enumerate(block):
                    height = 32 + sum(pic[2]+4 for pic in q['pictures'])
                    if index == 0 or self.y-height < 42:
                        self.space(height+30)
                        actual.setdefault(group,self.page)
                        suffix = '（续）' if index else f'    {len(block)} 题'
                        self.banner(f"{group:02}   {q['topic']}"+suffix)
                    q['page'] = self.page
                    info = f"{q['num']:03}     {q['paper']}   /   原卷第 {q['parts'][0][0]} 页   /   原题 {q['ref']}"
                    self.text(LEFT,self.y-11,info,10,BLUE)
                    self.y -= 19
                    for image,width,h in q['pictures']:
                        self.y -= h
                        self.canvas.drawImage(image,LEFT,self.y,width,h)
                        self.y -= 4
                    self.y -= 13
        self.new()
        self.banner('历年真题索引')
        papers = defaultdict(list)
        for q in rows:
            papers[q['paper']].append(q)
        for paper, items in papers.items():
            for start in range(0,len(items),10):
                self.space(91)
                self.text(LEFT,self.y-13,f'{paper}    收录 {len(items)} 组练习',11,BLUE)
                self.y -= 21
                batch = items[start:start+10]
                self.grid([(label,[(q[key],1) for q in batch]) for label,key in
                           [('原题号','ref'),('本册题号','num'),('本册页码','page')]])
        self.canvas.save()
        return actual


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest',type=Path)
    parser.add_argument('output',type=Path)
    args = parser.parse_args()
    if args.output.exists() or args.output.suffix.lower() != '.pdf':
        parser.error('请提供新的 PDF 文件名')
    data = json.loads(args.manifest.read_text(encoding='utf-8'))
    prepare(args.manifest.parent,data['questions'])
    with TemporaryDirectory() as temp:
        pages = Book(Path(temp)/'draft.pdf').render(data,{})
        result = Path(temp)/'book.pdf'
        if Book(result).render(data,pages) != pages:
            raise ValueError('分页变动，请复核目录')
        with args.output.open('xb') as output:
            output.write(result.read_bytes())


if __name__ == '__main__':
    main()
