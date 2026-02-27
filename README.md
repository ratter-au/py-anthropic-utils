# `ratter-au/py-anthropic-utils`

Python package for converting inputs & outputs for the [Anthropic SDK](https://github.com/anthropics/anthropic-sdk-python) to & from plain text.

**This is a work in progress.**

## Usage

```python
from anthropic_utils import (
  MESSAGE_ROLE_USER,
  MESSAGE_ROLE_LABEL_USER,
  CONTENT_TYPE_TEXT,
  message_to_str,
)

from anthropic import Anthropic

user_greeting = {
  "role": MESSAGE_ROLE_USER,
  "content": [
    {
      "type": CONTENT_TYPE_TEXT,
      "text": "Hello, Claude!",
    },
  ],
}

# Note that `message_to_str()` adds the label for the *next* role at
# the *end* of the message, which is surprising, but it corresponds
# to the way the underlying language model handles things.

print(MESSAGE_ROLE_LABEL_USER + message_to_str(user_greeting), end="", flush=True)

assistant_reply = Anthropic().messages.create(
  model="claude-haiku-4-5-20251001",
  temperature=0.0,
  max_tokens=256,
  messages=[ user_greeting ],
)

print(message_to_str(assistant_reply))
```

## License

The contents of this repository are released under
[the Creative Commons Attribution 4.0 International (CC-BY-4.0) license](./LICENSE.txt).
