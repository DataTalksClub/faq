---
id: 5f79f1df73
question: 'The picture judge fails with `400 BadRequestError: Conversation roles must
  alternate user/assistant/user/assistant` — what should I do?'
sort_order: 13
---

That error means the model API received a chat history where roles don’t strictly alternate as `user/assistant/user/assistant/...`.

In `module2.live_judge()`, the judge instructions are sent as a `system` message, followed by your `brief` and the `picture` as `user` messages. In your run (Gemma 3 27B on Token Factory), even a plain 512×512 test image reproduces the 400, so it’s not caused by the brief or the image.

Fix: build the judge `Agent` without separate instructions (i.e., don’t pass them as a `system` message), and instead prepend the instructions text at the start of the prompt you pass to `review_picture`.

Example:

```python
from pydantic_ai import Agent, PromptedOutput
from module2 import INSTRUCTIONS, Review, judge_model

rf = {
    "type": "json_schema",
    "json_schema": {"name": "review", "schema": Review.model_json_schema()},
}
judge = Agent(
    judge_model(),
    output_type=PromptedOutput(Review),
    model_settings={"temperature": 0, "extra_body": {"response_format": rf}},
)
brief = INSTRUCTIONS + "\n\n" + brief
```

Use the same adjusted `brief` when calling `review_picture` so the conversation roles remain valid for the judge model.