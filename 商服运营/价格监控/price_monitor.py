#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
东京万豪酒店价格监控脚本
自动抓取携程、Agoda、飞猪三个平台的价格数据
"""

import json
import csv
from datetime import datetime, timedelta
from pathlib import Path

# 配置
HOTEL_NAME = "东京万豪酒店"
OUTPUT_DIR = Path("/Users/liukun/.openclaw/workspace/商服运营/价格监控")
DATA_DIR = OUTPUT_DIR / "数据"
REPORT_DIR = OUTPUT_DIR / "报告"

# 确保目录存在
DATA_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

def calculate_dates():
    """计算 T+1, T+3, T+7, T+14 的日期"""
    today = datetime.now()
    dates = {
        'T+1': (today + timedelta(days=1)).strftime('%Y-%m-%d'),
        'T+3': (today + timedelta(days=3)).strftime('%Y-%m-%d'),
        'T+7': (today + timedelta(days=7)).strftime('%Y-%m-%d'),
        'T+14': (today + timedelta(days=14)).strftime('%Y-%m-%d'),
    }
    return dates

def save_to_csv(data, filename=None):
    """保存数据到 CSV 文件"""
    if filename is None:
        filename = f"价格数据_{datetime.now().strftime('%Y-%m')}.csv"
    
    filepath = DATA_DIR / filename
    
    # 如果文件存在，追加数据；否则创建新文件
    file_exists = filepath.exists()
    
    with open(filepath, 'a', newline='', encoding='utf-8-sig') as f:
        fieldnames = ['日期', '平台', '酒店名称', '房型', '价格', '评分', '点评数', '备注']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        
        if not file_exists:
            writer.writeheader()
        
        for row in data:
            writer.writerow(row)
    
    print(f"✅ 数据已保存到：{filepath}")
    return filepath

def generate_markdown_report(data, dates):
    """生成 Markdown 格式报告"""
    report_date = datetime.now().strftime('%Y-%m-%d %H:%M')
    
    # 按平台分组数据
    platforms = {}
    for row in data:
        platform = row['平台']
        if platform not in platforms:
            platforms[platform] = []
        platforms[platform].append(row)
    
    report = f"""# 东京万豪酒店价格监控报告

**报告生成时间**: {report_date}  
**监控酒店**: {HOTEL_NAME}  
**监控日期**: T+1, T+3, T+7, T+14

---

## 📊 价格数据总览

### 日期范围
| 代号 | 入住日期 | 说明 |
|------|---------|------|
| T+1 | {dates['T+1']} | 明天入住 |
| T+3 | {dates['T+3']} | 3 天后入住 |
| T+7 | {dates['T+7']} | 7 天后入住 |
| T+14 | {dates['T+14']} | 14 天后入住 |

---

## 🏨 各平台价格详情

"""
    
    # 添加各平台数据
    for platform, rows in platforms.items():
        report += f"### {platform}\n\n"
        report += "| 入住日期 | 房型 | 价格 (¥) | 评分 | 点评数 | 备注 |\n"
        report += "|---------|------|---------|------|--------|------|\n"
        
        for row in rows:
            price = f"{row['价格']}" if row['价格'] != '待抓取' else '待抓取'
            report += f"| {row['日期']} | {row['房型']} | {price} | {row['评分']} | {row['点评数']} | {row['备注']} |\n"
        
        report += "\n"
    
    # 添加价格对比分析
    report += """---

## 📈 价格对比分析

### 最低价平台

"""
    
    # 找出每个日期的最低价
    for date_label, date in dates.items():
        min_price = float('inf')
        min_platform = None
        
        for row in data:
            if row['日期'] == date and row['价格'] != '待抓取':
                try:
                    price = float(row['价格'].replace(',', ''))
                    if price < min_price:
                        min_price = price
                        min_platform = row['平台']
                except:
                    pass
        
        if min_platform:
            report += f"- **{date_label} ({date})**: {min_platform} - ¥{min_price:.0f}\n"
        else:
            report += f"- **{date_label} ({date})**: 暂无数据\n"
    
    report += f"""
---

## 📝 数据说明

- **数据来源**: 携程、Agoda、飞猪官方网站
- **价格类型**: 基础房型最低价格（含税）
- **更新时间**: 每日自动更新
- **备注**: 价格可能随时变动，以实际预订为准

---

**报告状态**: 自动生成  
**下次更新**: 明日 09:00
"""
    
    # 保存报告
    report_file = REPORT_DIR / f"东京万豪酒店价格报告_{datetime.now().strftime('%Y-%m-%d')}.md"
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(f"✅ 报告已生成：{report_file}")
    return report_file

def generate_excel_template():
    """生成 Excel 模板（使用 CSV 格式，可用 Excel 打开）"""
    dates = calculate_dates()
    
    # 创建完整的数据模板
    data = []
    platforms = ['携程', 'Agoda', '飞猪']
    
    for platform in platforms:
        for label, date in dates.items():
            data.append({
                '日期': date,
                '平台': platform,
                '酒店名称': HOTEL_NAME,
                '房型': '待抓取',
                '价格': '待抓取',
                '评分': '待抓取',
                '点评数': '待抓取',
                '备注': label
            })
    
    # 保存模板
    template_file = DATA_DIR / f"价格监控模板_{datetime.now().strftime('%Y-%m')}.csv"
    with open(template_file, 'w', newline='', encoding='utf-8-sig') as f:
        fieldnames = ['日期', '平台', '酒店名称', '房型', '价格', '评分', '点评数', '备注']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
    
    print(f"✅ Excel 模板已生成：{template_file}")
    return template_file

def main():
    """主函数"""
    print("=" * 60)
    print("🏨 东京万豪酒店价格监控系统")
    print("=" * 60)
    
    # 计算日期
    dates = calculate_dates()
    print(f"\n📅 监控日期:")
    for label, date in dates.items():
        print(f"   {label}: {date}")
    
    # 生成 Excel 模板
    print(f"\n📋 生成数据模板...")
    generate_excel_template()
    
    # 生成示例报告
    print(f"\n📊 生成示例报告...")
    sample_data = []
    for platform in ['携程', 'Agoda', '飞猪']:
        for label, date in dates.items():
            sample_data.append({
                '日期': date,
                '平台': platform,
                '酒店名称': HOTEL_NAME,
                '房型': '待抓取',
                '价格': '待抓取',
                '评分': '待抓取',
                '点评数': '待抓取',
                '备注': label
            })
    
    generate_markdown_report(sample_data, dates)
    
    print("\n" + "=" * 60)
    print("✅ 初始化完成！")
    print("=" * 60)
    print(f"\n📁 数据目录：{DATA_DIR}")
    print(f"📁 报告目录：{REPORT_DIR}")
    print("\n💡 下一步:")
    print("   1. 使用 Agent Browser 抓取实际价格数据")
    print("   2. 更新 CSV 文件中的价格信息")
    print("   3. 设置定时任务自动执行")
    print("=" * 60)

if __name__ == '__main__':
    main()
