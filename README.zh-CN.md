# LangChain 小红书评论工具与单次授权

[English](README.en.md) · [OneFeedAPI](README.md)

将查价工具和已授权的请求分开绑定。先确定笔记编号和预算，再把单次读取工具交给执行步骤。翻到下一页时游标变化，应重新确认请求。

## 示例与结果核对

```sh
python -m pip install langchain-onefeedapi==0.1.0
```

```python
from langchain_onefeedapi import describe_social_api
print(describe_social_api.invoke({'capability':'xiaohongshu.notes.comments.list'}))
```

预览会返回 id、price 和 max_charge。

## 相关接口与参数

- [小红书笔记评论](https://onefeedapi.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github&utm_medium=referral&utm_campaign=langchain-onefeedapi&utm_content=reference_zh)

仅使用已授权的公开数据。样例中的记录是虚构的。实时请求可能计费，翻页前请查看单次费用并设置预算。

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=langchain-onefeedapi&utm_content=guide_zh&capability=xiaohongshu.notes.comments.list) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=langchain-onefeedapi&utm_content=guide_zh)
