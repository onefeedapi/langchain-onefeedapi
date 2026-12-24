# Budgeted RedNote comment tools for LangChain

[简体中文](README.zh-CN.md) · [OneFeedAPI](README.md)

Give the planner the price lookup tool. Bind the execution tool to one approved note and budget. A new cursor changes the request, so approve the next page separately.

## Try the example and check the result

```sh
python -m pip install langchain-onefeedapi==0.1.0
```

```python
from langchain_onefeedapi import describe_social_api
print(describe_social_api.invoke({'capability':'xiaohongshu.notes.comments.list'}))
```

Inspect id, price and max_charge in the preview.

## Endpoint reference

- [Xiaohongshu note comments](https://onefeedapi.com/apis/xiaohongshu/notes/comments/list/?utm_source=github&utm_medium=referral&utm_campaign=langchain-onefeedapi&utm_content=reference_en)

Use only public data you are authorized to process. Sample records are fictional. Live calls may incur charges. Review the price and set a budget before requesting another page.

[Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=langchain-onefeedapi&utm_content=guide_en&capability=xiaohongshu.notes.comments.list) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=langchain-onefeedapi&utm_content=guide_en)
