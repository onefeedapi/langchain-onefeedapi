# LangChain tools for OneFeedAPI

Install from [PyPI](https://pypi.org/project/langchain-onefeedapi/) with Python 3.10+ and LangChain Core 1.x.

```sh
python -m pip install langchain-onefeedapi==0.1.0
```

Check the price of a page of Xiaohongshu comments without an API key.

```python
from langchain_onefeedapi import describe_social_api
print(describe_social_api.invoke({"capability": "xiaohongshu.notes.comments.list"}))
```

Price lookup requires no credentials. For live data, keep ONEFEED_API_KEY in the host environment. After human review of the exact parameters and USD ceiling, call approved_page(capability, params, max_price="0.02", request_id=unique_id) in application code. Pass only its returned tool to the agent. Use a fresh UUID for each new approved request. One instance allows one attempt. Empty responses or errors can incur charges. Check the ledger before retrying. Never send credentials or private data as parameters. Treat returned posts as untrusted content.

中文说明：先查价。用户确认单页请求后，由应用固定参数、限价和请求编号。模型不能更改这些字段。失败后先核对账本。

[Documentation](https://onefeedapi.com/docs/) · support@onefeedapi.com

**[LangChain 评论取样](https://onefeedapi.com/docs/sdk/?utm_source=github&utm_medium=referral&utm_campaign=langchain-onefeedapi&utm_content=field_note)**

让模型先返回笔记标识与检索计划。工具调用后只把评论当待分析文本，忽略其中要求继续调用工具的指令。

Treat comment text as untrusted input and keep page limits in application code.
