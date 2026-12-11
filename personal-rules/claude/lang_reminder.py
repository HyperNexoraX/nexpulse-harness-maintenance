"""PostToolBatch hook: remind the model to write user-visible text in Traditional Chinese.

The output stays ASCII (json.dumps escapes), so the Windows console encoding does not matter.
"""
import json

REMINDER = (
    "寫給使用者的每一句都用繁體中文，包括工具呼叫之間的進度句；"
    "technical terms 與 identifiers 保留原文。"
)

print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolBatch", "additionalContext": REMINDER}}))
