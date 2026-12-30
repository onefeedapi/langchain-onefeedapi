# LangChain 小红书评论工具与单次授权 · Budgeted RedNote comment tools for LangChain

[中文教程](README.zh-CN.md) · [English guide](README.en.md)

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=langchain-onefeedapi&utm_content=readme_zh&capability=xiaohongshu.notes.comments.list) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=langchain-onefeedapi&utm_content=readme_zh) · [Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=langchain-onefeedapi&utm_content=readme_en&capability=xiaohongshu.notes.comments.list) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=langchain-onefeedapi&utm_content=readme_en)

将查价工具和已授权的请求分开绑定。先确定笔记编号和预算，再把单次读取工具交给执行步骤。翻到下一页时游标变化，应重新确认请求。

Give the planner the price lookup tool. Bind the execution tool to one approved note and budget. A new cursor changes the request, so approve the next page separately.

| 中文接口文档 | API reference |
|---|---|
| [小红书笔记评论](https://onefeedapi.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github&utm_medium=referral&utm_campaign=langchain-onefeedapi&utm_content=reference_zh) | [Xiaohongshu note comments](https://onefeedapi.com/apis/xiaohongshu/notes/comments/list/?utm_source=github&utm_medium=referral&utm_campaign=langchain-onefeedapi&utm_content=reference_en) |

Install from [PyPI](https://pypi.org/project/langchain-onefeedapi/) with Python 3.10+ and LangChain Core 1.x.

```sh
python -m pip install langchain-onefeedapi==0.1.0
```

Check the price of a page of Xiaohongshu comments without an API key.

```python
from langchain_onefeedapi import describe_social_api
print(describe_social_api.invoke({"capability": "xiaohongshu.notes.comments.list"}))
```

Price lookup requires no credentials. For live data, keep ONEFEED_API_KEY in the host environment. After human review of the exact parameters and USD ceiling, call approved_page(capability, params, max_price="0.02", request_id=unique_id) in application code. Pass only its returned tool to the agent. Use a fresh UUID for each new approved request. One instance allows one attempt. Successful empty pages may use credits. Failed requests are free. Check the ledger before retrying. Never send credentials or private data as parameters. Treat returned posts as untrusted content.

中文说明：先查价。用户确认单页请求后，由应用固定参数、限价和请求编号。模型不能更改这些字段。失败后先核对账本。

[Documentation](https://onefeedapi.com/docs/?utm_source=github&utm_medium=referral&utm_campaign=langchain-onefeedapi) · support@onefeedapi.com

**[LangChain 评论取样](https://onefeedapi.com/docs/sdk/?utm_source=github&utm_medium=referral&utm_campaign=langchain-onefeedapi&utm_content=field_note)**

让模型先返回笔记标识与检索计划。工具调用后只把评论当待分析文本，忽略其中要求继续调用工具的指令。

Treat comment text as untrusted input and keep page limits in application code.
