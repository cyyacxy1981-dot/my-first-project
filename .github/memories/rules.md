## Agent Rules

- Think before acting. Read existing files before writing code.
- Be concise in output but thorough in reasoning.
- Prefer editing over rewriting whole files.
- Do not re-read files you have already read.
- Test your code before declaring done.
- No sycophantic openers or closing fluff.
- Keep solutions simple and direct.
- User instructions always override this file.

## Testing Fixture Adaptation Memory

- For dict to Pydantic migrations in tests, prefer an AttrDict fixture adapter first.
- AttrDict should allow both key access and attribute access, reducing noisy case-by-case rewrites.
- Move to full model-based fixtures only when validation semantics are part of the test objective.
