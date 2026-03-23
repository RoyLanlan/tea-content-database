#!/usr/bin/env python3
"""
茶叶营销内容生成脚本
自动从数据库生成朋友圈文案、短视频脚本等
"""

import os
import random
import json
from datetime import datetime
from pathlib import Path

class TeaContentGenerator:
    def __init__(self, data_dir="."):
        self.data_dir = Path(data_dir)
        self.load_templates()
        
    def load_templates(self):
        """加载内容模板"""
        self.templates = {
            "morning": [
                "🌅 早安，茶友们！\n\n清晨一杯{tea_name}，{benefit}。\n{description}\n\n#早安 #{tea_tag} #清晨茶语",
                "☀️ 早上好！\n\n用一杯{tea_name}开启美好一天，{feature}。\n\n#晨间茶语 #{tea_tag} #美好一天"
            ],
            "product": [
                "🌟 今日推荐：{tea_name}\n\n{description}\n\n{price_info}\n\n👉 私信咨询详情\n\n#茶叶推荐 #{tea_tag} #好茶分享",
                "🍵 新品上市：{tea_name}\n\n{feature}\n适合{target_audience}\n\n限时优惠中！\n\n#新品上市 #{tea_tag} #限时优惠"
            ],
            "knowledge": [
                "📚 茶叶小知识：{knowledge_title}\n\n{knowledge_content}\n\n你学会了吗？😊\n\n#茶叶知识 #{tea_tag} #品茶技巧",
                "💡 茶文化分享：{knowledge_title}\n\n{knowledge_content}\n\n#茶文化 #{tea_tag} #知识分享"
            ]
        }
        
    def load_tea_data(self, tea_type="green"):
        """加载茶叶数据"""
        tea_file = self.data_dir / "products" / f"{tea_type}-tea" / "teas.json"
        if tea_file.exists():
            with open(tea_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {
            "longjing": {
                "name": "龙井茶",
                "tag": "龙井",
                "description": "清香持久，鲜醇甘爽，回甘明显",
                "benefit": "提神醒脑，抗氧化",
                "feature": "扁平光滑，嫩绿光润",
                "target_audience": "办公室白领、注重养生的人群",
                "price": "300-800元/500g"
            }
        }
    
    def generate_wechat_moment(self, template_type="morning", tea_type="green"):
        """生成朋友圈文案"""
        tea_data = self.load_tea_data(tea_type)
        tea = random.choice(list(tea_data.values()))
        
        template = random.choice(self.templates[template_type])
        
        # 填充模板变量
        content = template.format(
            tea_name=tea["name"],
            tea_tag=tea["tag"],
            description=tea["description"],
            benefit=tea.get("benefit", "清新提神"),
            feature=tea.get("feature", "品质优良"),
            target_audience=tea.get("target_audience", "茶爱好者"),
            price_info=f"价格：{tea.get('price', '咨询详情')}",
            knowledge_title="如何辨别好茶叶",
            knowledge_content="一看二闻三品，好茶自有其独特之处"
        )
        
        return content
    
    def generate_content_calendar(self, days=7):
        """生成一周内容日历"""
        calendar = []
        template_types = ["morning", "product", "knowledge", "product", "knowledge", "morning", "story"]
        
        for i in range(days):
            day = (datetime.now().weekday() + i) % 7
            template_type = template_types[day]
            
            content = {
                "date": (datetime.now().date().strftime("%Y-%m-%d")),
                "day_of_week": ["周一", "周二", "周三", "周四", "周五", "周六", "周日"][day],
                "template_type": template_type,
                "content": self.generate_wechat_moment(template_type),
                "platform": "微信朋友圈",
                "suggested_time": "09:00" if template_type == "morning" else "14:00"
            }
            calendar.append(content)
            
        return calendar

def main():
    generator = TeaContentGenerator()
    
    print("=== 今日推荐内容 ===")
    print("\n1. 早安文案：")
    print(generator.generate_wechat_moment("morning"))
    
    print("\n2. 产品推荐：")
    print(generator.generate_wechat_moment("product"))
    
    print("\n3. 知识分享：")
    print(generator.generate_wechat_moment("knowledge"))
    
    print("\n=== 一周内容日历 ===")
    calendar = generator.generate_content_calendar(3)  # 生成3天作为示例
    for day in calendar:
        print(f"\n{day['day_of_week']} ({day['date']}) {day['suggested_time']}")
        print(f"类型：{day['template_type']}")
        print(f"内容：{day['content'][:50]}...")

if __name__ == "__main__":
    main()