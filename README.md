# 🍵 茶叶营销内容数据库

一个为茶叶店主设计的自动化内容生成和管理系统，帮助实现7×24小时营销自动化。

## ✨ 功能特点

- **产品数据库**：结构化存储茶叶产品信息
- **营销文案库**：朋友圈、短视频脚本等各类文案模板
- **客户案例库**：成功案例和客户评价管理
- **内容生成器**：自动生成每日营销内容
- **发布计划**：一周内容日历规划

## 📁 项目结构

```
tea-content-database/
├── products/                    # 茶叶产品库
│   ├── green-tea/              # 绿茶（龙井、碧螺春等）
│   ├── black-tea/              # 红茶（祁门、滇红等）
│   ├── oolong-tea/             # 乌龙茶（铁观音、大红袍等）
│   └── puer-tea/               # 普洱茶（生普、熟普）
├── marketing/                   # 营销文案库
│   ├── wechat-moments/         # 朋友圈文案模板
│   ├── short-video-scripts/    # 短视频脚本
│   ├── product-descriptions/   # 产品详细描述
│   └── knowledge-articles/     # 茶叶知识文章
├── customers/                   # 客户案例
│   ├── case-studies/           # 成功案例
│   └── testimonials/           # 客户评价
├── templates/                   # 内容模板
│   ├── daily-post.md           # 日常发布模板
│   ├── promotion.md            # 促销活动模板
│   └── festival.md             # 节日营销模板
└── scripts/                    # 自动化脚本
    ├── generate-content.py     # 内容生成脚本
    └── schedule-posts.py       # 发布计划脚本（开发中）
```

## 🚀 快速开始

### 1. 添加你的茶叶产品
编辑 `products/` 目录下的文件，添加你的茶叶信息：
- 品种、产地、口感描述
- 冲泡方法、适合人群
- 价格区间、营销卖点

### 2. 使用内容生成器
```bash
cd scripts
python3 generate-content.py
```

### 3. 自定义营销文案
编辑 `marketing/` 目录下的模板文件，根据你的品牌风格调整文案。

## 📅 内容日历建议

- **周一**：新品推荐
- **周二**：茶叶知识分享
- **周三**：客户故事/评价
- **周四**：冲泡技巧教学
- **周五**：周末特惠活动
- **周六**：茶文化深度分享
- **周日**：生活感悟/茶与生活

## 🔧 技术栈

- **存储**：Markdown 文件（简单易维护）
- **脚本**：Python 3（内容生成自动化）
- **版本控制**：Git + GitHub
- **未来扩展**：Web 界面、数据库、API 接口

## 📈 预期效果

1. **时间节省**：减少80%的内容创作时间
2. **内容质量**：保持专业性和一致性
3. **客户互动**：增加客户粘性和复购率
4. **销售增长**：通过持续营销提升销售额

## 🤝 贡献指南

1. Fork 本仓库
2. 创建你的分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 👥 支持

如有问题或建议，请：
1. 查看 [Issues](https://github.com/RoyLanlan/tea-content-database/issues)
2. 提交新的 Issue
3. 或通过其他方式联系维护者

---
**让茶叶营销变得简单高效！** 🍃
