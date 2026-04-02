#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成小学三年级作文点评和范文 PDF
"""

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.enums import TA_CENTER, TA_LEFT

# 尝试注册中文字体
try:
    pdfmetrics.registerFont(pdffonts.TTFont('SimSun', '/System/Library/Fonts/Supplemental/Songti.ttc'))
    font_name = 'SimSun'
except:
    try:
        pdfmetrics.registerFont(pdffonts.TTFont('STSong', '/System/Library/Fonts/STSong.ttf'))
        font_name = 'STSong'
    except:
        font_name = 'Helvetica'

def create_review_pdf(filename):
    """创建作文点评 PDF"""
    doc = SimpleDocTemplate(filename, pagesize=A4,
                            rightMargin=2*cm, leftMargin=2*cm,
                            topMargin=2*cm, bottomMargin=2*cm)
    
    styles = getSampleStyleSheet()
    
    # 自定义样式
    title_style = ParagraphStyle(
        'ChineseTitle',
        parent=styles['Heading1'],
        fontSize=18,
        leading=24,
        alignment=TA_CENTER,
        spaceAfter=20
    )
    
    heading_style = ParagraphStyle(
        'ChineseHeading',
        parent=styles['Heading2'],
        fontSize=14,
        leading=20,
        spaceBefore=15,
        spaceAfter=10
    )
    
    normal_style = ParagraphStyle(
        'ChineseNormal',
        parent=styles['Normal'],
        fontSize=11,
        leading=16,
        spaceAfter=8
    )
    
    story = []
    
    # 标题
    story.append(Paragraph("📝 小学三年级作文点评", title_style))
    story.append(Paragraph("《我的植物朋友》", title_style))
    story.append(Spacer(1, 0.5*cm))
    
    # 基本信息表
    info_data = [
        ["项目", "内容"],
        ["题目", "我的植物朋友"],
        ["作者", "三年级学生"],
        ["得分", "27 分（满分约 30 分）✅ 优秀"],
        ["写作对象", "仙人掌（'带刺的小将军'）"]
    ]
    
    info_table = Table(info_data, colWidths=[4*cm, 10*cm])
    info_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.black),
        ('FONTNAME', (0, 0), (-1, -1), font_name),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(info_table)
    story.append(Spacer(1, 1*cm))
    
    # 写得好的地方
    story.append(Paragraph("🌟 写得好的地方", heading_style))
    
    good_points = [
        "1️⃣ <b>拟人化手法生动</b>：给仙人掌起名"带刺的小将军"，让植物有了人格",
        "2️⃣ <b>观察顺序清晰</b>：远看→近看→触摸，条理清楚",
        "3️⃣ <b>比喻句丰富</b>：像毛绒玩具、像王冠上的痘痘、像锋利的宝剑",
        "4️⃣ <b>对比手法</b>：用排比对比突出仙人掌的独特",
        "5️⃣ <b>抓住核心特点</b>：写出仙人掌生命力顽强"
    ]
    
    for point in good_points:
        story.append(Paragraph(point, normal_style))
    
    story.append(Spacer(1, 0.5*cm))
    
    # 可以提升的地方
    story.append(Paragraph("🔧 可以提升的地方", heading_style))
    
    improvements = [
        "1️⃣ <b>开头矛盾</b>：开头说"不是最喜欢"，结尾说"最喜欢"，需统一",
        "2️⃣ <b>细节准确性</b>：仙人掌有刺不能摸，描写要更准确",
        "3️⃣ <b>增加感受</b>：可以写和仙人掌之间的小故事",
        "4️⃣ <b>结尾升华</b>：可以加一句"我要学习仙人掌坚强不屈的精神""
    ]
    
    for imp in improvements:
        story.append(Paragraph(imp, normal_style))
    
    story.append(Spacer(1, 1*cm))
    
    # 总体评价
    story.append(Paragraph("📊 总体评价", heading_style))
    story.append(Paragraph("这是一篇<b>优秀的三年级作文</b>！结构完整，修辞丰富，观察细致。稍加修改，可以更上一层楼！👏", normal_style))
    
    story.append(Spacer(1, 1*cm))
    
    # 给家长的建议
    story.append(Paragraph("💡 给家长的建议", heading_style))
    
    suggestions = [
        "• <b>鼓励</b>：多表扬比喻句和观察力，增强孩子写作信心",
        "• <b>引导</b>：让孩子多写"我和植物的故事"，增加真情实感",
        "• <b>阅读</b>：多读优秀范文，积累好词好句",
        "• <b>观察</b>：带孩子真实观察植物，用五感去体验"
    ]
    
    for sug in suggestions:
        story.append(Paragraph(sug, normal_style))
    
    doc.build(story)
    print(f"✅ 点评 PDF 已生成：{filename}")

def create_sample_essay_pdf(filename):
    """创建范文 PDF"""
    doc = SimpleDocTemplate(filename, pagesize=A4,
                            rightMargin=2*cm, leftMargin=2*cm,
                            topMargin=2*cm, bottomMargin=2*cm)
    
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'ChineseTitle',
        parent=styles['Heading1'],
        fontSize=18,
        leading=24,
        alignment=TA_CENTER,
        spaceAfter=20
    )
    
    normal_style = ParagraphStyle(
        'ChineseNormal',
        parent=styles['Normal'],
        fontSize=12,
        leading=20,
        spaceAfter=10
    )
    
    story = []
    
    # 标题
    story.append(Paragraph("✨ 三年级范文参考", title_style))
    story.append(Paragraph("《我的植物朋友》", title_style))
    story.append(Spacer(1, 1*cm))
    
    # 范文内容
    essay = """我家阳台上住着一位特殊的"小客人"，它是一盆仙人掌，我给它取名叫"绿将军"。

<b>【开头：点题 + 昵称】</b>
直接点明写作对象，并起了一个有趣的昵称。

远看，绿将军穿着一身深绿色的铠甲，笔直地站在那里，像一位守卫阳台的小士兵。它的身体一节一节的，就像叠在一起的绿色积木。

<b>【第二段：远看 + 比喻】</b>
从远处观察，用比喻句描写外形。

走近一看，我发现绿将军身上长满了密密麻麻的小刺。这些刺有的是白色的，有的是淡黄色的，摸起来硬硬的。妈妈说，这些刺其实是仙人掌的叶子，为了减少水分蒸发才变成这样的。我恍然大悟，原来仙人掌这么聪明！

<b>【第三段：近看 + 知识】</b>
走近观察细节，并加入学到的知识。

最神奇的是，仙人掌的生命力特别顽强。去年暑假，我们全家出去旅游，半个月没给它浇水。回来后，我以为它肯定枯死了，没想到它还是绿油油的，精神抖擞地站在那里。而旁边那盆漂亮的吊兰，却因为缺水枯萎了。那一刻，我对绿将军佩服得五体投地！

<b>【第四段：具体事例】</b>
用真实经历说明仙人掌生命力顽强，很有说服力。

听爸爸说，仙人掌还会开花呢！花朵是淡黄色的，像一个小喇叭。虽然我没有亲眼见过，但我很期待那一天。

<b>【第五段：期待】</b>
写出对未来的期待，让文章更有温度。

我喜欢我的植物朋友——仙人掌。它不仅可爱，还教会我一个道理：<b>做人要像仙人掌一样，不怕困难，坚强勇敢！</b>

<b>【结尾：点题 + 升华】</b>
总结全文，并升华主题，写出自己的感悟。
"""
    
    for para in essay.split('\n\n'):
        if para.strip():
            story.append(Paragraph(para.strip(), normal_style))
            story.append(Spacer(1, 0.3*cm))
    
    doc.build(story)
    print(f"✅ 范文 PDF 已生成：{filename}")

if __name__ == '__main__':
    create_review_pdf('/Users/liukun/.openclaw/workspace/作文点评_三年级.pdf')
    create_sample_essay_pdf('/Users/liukun/.openclaw/workspace/作文范文_三年级.pdf')
    print("\n🎉 所有 PDF 已生成完成！")
