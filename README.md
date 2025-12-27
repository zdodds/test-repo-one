# Markdown Examples and Features

This README demonstrates various markdown capabilities available in modern markdown processors.

## Table of Contents

- [Headers](#headers)
- [Text Formatting](#text-formatting)
- [Lists](#lists)
- [Links and Images](#links-and-images)
- [Code Blocks](#code-blocks)
- [Tables](#tables)
- [Blockquotes](#blockquotes)
- [Horizontal Rules](#horizontal-rules)
- [Task Lists](#task-lists)
- [Emoji](#emoji)
- [Footnotes](#footnotes)

## Headers

# H1 Header
## H2 Header
### H3 Header
#### H4 Header
##### H5 Header
###### H6 Header

## Text Formatting

**Bold text** can be created with double asterisks or __double underscores__.

*Italic text* can be created with single asterisks or _single underscores_.

***Bold and italic*** can be combined with triple asterisks.

~~Strikethrough~~ uses double tildes.

You can combine them: **bold with _italic_ inside**.

## Lists

### Unordered Lists

- Item 1
- Item 2
  - Nested item 2.1
  - Nested item 2.2
    - Deeply nested item
- Item 3

### Ordered Lists

1. First item
2. Second item
   1. Nested item 2.1
   2. Nested item 2.2
3. Third item

### Mixed Lists

1. Numbered item
   - Bullet point
   - Another bullet
2. Another numbered item

## Links and Images

[GitHub](https://github.com) is a link.

[Link with title](https://github.com "GitHub Homepage")

![Alt text for image](https://via.placeholder.com/150 "Image title")

Reference-style links: [reference link][ref]

[ref]: https://github.com

## Code Blocks

Inline `code` uses backticks.

```python
# Python code block with syntax highlighting
def hello_world():
    print("Hello, World!")
    return True
```

```javascript
// JavaScript code block
function reverseCase(text) {
    return text.split('').map(c => {
        if (c === c.toUpperCase()) {
            return c.toLowerCase();
        } else {
            return c.toUpperCase();
        }
    }).join('');
}
```

```bash
# Bash commands
echo "Hello from bash"
ls -la
```

## Tables

| Column 1 | Column 2 | Column 3 |
|----------|----------|----------|
| Row 1    | Data     | More     |
| Row 2    | Data     | More     |

| Left-aligned | Center-aligned | Right-aligned |
|:-------------|:--------------:|--------------:|
| Left         | Center         | Right         |
| Text         | Text           | Text          |

## Blockquotes

> This is a blockquote.
> It can span multiple lines.

> Nested blockquotes:
>> This is nested.
>> It's indented further.

> **Formatted text** in blockquotes works too!
> - Lists
> - Also work

## Horizontal Rules

---

___

***

## Task Lists

- [x] Completed task
- [x] Another completed task
- [ ] Incomplete task
- [ ] Another incomplete task
  - [x] Nested complete task
  - [ ] Nested incomplete task

## Emoji

:smile: :rocket: :heart: :+1: :tada:

You can use emoji shortcodes or actual emoji: 😀 🚀 ❤️ 👍 🎉

## Footnotes

Here's a sentence with a footnote[^1].

Another reference[^2].

[^1]: This is the first footnote.
[^2]: This is the second footnote with more detail.

## Advanced Features

### Definition Lists

Term 1
: Definition 1

Term 2
: Definition 2a
: Definition 2b

### Superscript and Subscript

This is <sup>superscript</sup> and this is <sub>subscript</sub>.

### HTML Elements

You can use <kbd>Ctrl</kbd> + <kbd>C</kbd> for keyboard shortcuts.

<details>
<summary>Click to expand collapsible section</summary>

This content is hidden until expanded!

- Hidden item 1
- Hidden item 2

</details>

### Mathematical Expressions

Inline math: $E = mc^2$

Block math:

$$
\sum_{i=1}^{n} i = \frac{n(n+1)}{2}
$$

### Diagrams (Mermaid)

```mermaid
graph TD;
    A[Start] --> B{Decision};
    B -->|Yes| C[Result 1];
    B -->|No| D[Result 2];
    C --> E[End];
    D --> E;
```

### Highlight

==Highlighted text== (may need specific markdown processors)

### Alerts/Callouts (GitHub-style)

> [!NOTE]
> Useful information that users should know, even when skimming content.

> [!TIP]
> Helpful advice for doing things better or more easily.

> [!IMPORTANT]
> Key information users need to know to achieve their goal.

> [!WARNING]
> Urgent info that needs immediate user attention to avoid problems.

> [!CAUTION]
> Advises about risks or negative outcomes of certain actions.

---

## About This Repository

This repository contains examples of:

1. **README.md** - This file with markdown examples
2. **recursion.py** - Python script with recursive vowel counting
3. **test.html** - HTML interface for text case reversal

Feel free to explore and modify these files!
