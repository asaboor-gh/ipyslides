"""
CSS styles and XMarkdown syntax documentation for ipyslides.
This file contains descriptive text strings explaining available formatting options.
"""

from ..xmd import xmd, _md_extensions

css_styles = '''
Use any or combination of these styles in markdown blocks or `css_class` argument of writing functions:
                       
| css_class         | Formatting Style                                                                    
|:------------------|:---------------------------------------------------------
 `text-[value]`     | [value] should be one of tiny, small, big, large, huge.
 `align-[value]`    | [value] should be one of left, right, center, top, or bottom.
 `[h,v]center `     | Center content horizontally and/or vertically within a container. {: .hcenter .vcenter}
 `[h,v]rules`       | Horizontal and vertical rules between children of a node. Combined with `ul` or `ol` for lists gives nice effect and can be used to create tabular grids.
 `rtl`              | اردو،  فارسی، عربی، ۔۔۔ {: .rtl}
 `info`             | Blue text. {: .info}
 `warning`          | Orange text. {: .warning}
 `success`          | Green text. {: .success}
 `alert`            | Red text. {: .alert}
 `accent`           | Accent colored text. {: .accent}
 `muted`            | Muted or less prominent text, preserves the original color but makes it less visible. {: .muted}
 `note`             | Text with note icon, use `::: node.mode` blocks for flexible notes. {: .note}
 `export-only`      | Hidden on main slides, but will appear in exported slides.
 `jupyter-only`     | Hidden on exported slides, but will appear on main slides.
 `block`            | Block of text/objects {: .block}
 `block-[color]`    | Block of text/objects with specific background color from <br> clear, red, green, blue, yellow, cyan, magenta, purple, orange.
 `raw-text`         | Text will be shown as printed style. {: .raw-text}
 `focus-self`       | Double-click on element to zoom into popup view. Double-click again or navigate slides to exit. {: .focus-self}
 `focus-child`      | Focus on child objects of node with this class. Same double-click to zoom in/out behavior.
 `column`           | Inside `columns`, if an element with no siblings has `column` class, it will stretch to full height of columns no matter how deeply nested it is.
 `details-grid`     | A container that uses CSS grid layout for its child `details` elements. Set shared `name` for the group of details to manage their open state exclusively.

Besides these CSS classes, you always have `Slide.css`, `Slides.html('style',...)` functions at your disposal.
'''
# as function to let any call use escaped functions, otherwise they are lost on first use
xmd_syntax = rf'''
## Extended Markdown
--                                     
Extended syntax on top of [Python-Markdown](https://python-markdown.github.io/) supports almost full presentation from Markdown.

**Presentation Structure**{{.text-big}}

Slides and Parts Separators
: Double plus `++` (`pause` in Python) can be used to increment objects in parts on a slide.
A `columns.paused` block at first nesting level with `++` inside it also creates incremental reveal of columns and rows.
Note that only `++` allows content on same line after it and following lines.
Triple dashes `---` separator is used to split text in slides inside markdown content of synced markdown file.
`---` should be on their own lines in main content (not inside block syntax) to be recognized as slide separators.

Sections & TOC
: [alert! [section\! content \/] /] to add a section that will appear in the table of contents.
Use [code! [section\! : True \.. content \/] /] to mark the beginning of supplemental slides with True parameter in section command.
Slides in this section remain navigable, use supplemental numbering (`S.1`, `S.2`, ...), and do not advance the main progress bar.
[alert! [toc\! Table of content header text\/] /] to add a table of contents. See `ipyslides.docs()` for creating a `TOC` accompanied by section summary.

Notes
: [alert! [notes\! These are slide notes \/] /] to add notes to current slide.

Backgrounds
: [alert! [bg\! image_src_or_path \/] /] to set background for the current slide.
If multiple `bg` calls are used in one slide, the last one wins.
Use [alert! [bg\! image_src_or_path \.. opacity=0.4, contain=True, filter='blur(2px)' \/] /] for options. `contain` must be `True` or `False`.

Including Files
: [alert! [load\! markdown_file.md \.. start:optional, end:optional \/] /] to load a file in markdown format and flatten its content inline.
These files are watched for edits if included in synced markdown file via `Slides.sync_with_file`.

Citations
: - [alert! [\@key1,\@key2] /] to add citation to current slide. citations are automatically added in suitable place and should be set once using `Slides.set_citations` function (or see below).
- You can add [alert! [refs\! \.. ncol \/] /] or [code! Slides.refs /] to add citations anywhere on slide (it can also cite same way as inline `[\@key\!]`.). If `ncol` is not given, it will be picked from layout settings.
  Using [alert! [refs\! key1;key2;key3 \.. ncol \/] /] will show only citations for given keys on that place. It is useful on slides with frames to show relevant citations on each frame.
  Unused citations will be added automatically at end of slide. This method also allows plain citations (; or newline separated) without storing them in the citations dictionary.
- Force citations to be shown inline by appending a !, such as [alert! [\@key1! \@key2] /], where `key2` will be shown in footnote style and `key1!` will display inline citation in that order.
- At the end of synced markdown file (through `Slides.sync_with_file`), you can add citations under `--- citations ---` which will be parsed and added to slides. This syntax is exclusive to 
  synced file only. Under this block, you can add plain citations or load a file as shown in below example.

[code! : "markdown" ..
 --- citations ---
 key1: Saboor et. al., 2025
 key2: A citations can span multiple lines, but key should start on new line
/]

--

**Content Blocks**{{.text-big}}

The general block syntax is `::: type-or-classes [args] attributes`.

- You can use `/` to divide css properties from node attributes such as `::: note.info border="1px solid red" / id="mynote" dir="ltr"`. 
  Node attributes come after `/` and can include non-value attributes such as `open`, `disabled` etc. 'data-' prefixed attributes can appear anywhere.
- You can create inline blocks by adding `>` in header (only takes effect if body is empty), such as `::: .block-red > text` will create a block with red background and text inside.
- No content after `>` in header is considered as empty block and void html tags such as `img` are self-closed automatically. For general void tags such as svg elements, use proper html syntax instead.
- Both `>` and `/` can be escaped in header by backslash to interpret them as literal characters instead of block body and attributes splitters respectively. 
- You can optionally continue block header on next multiple adjacent lines with `:` at start of each line. This multiline header is not available in \`\`\` blocks.
- Theme colors such as `fg1=red bg2=black` upto 3, can be assigned for each block to tweak look and feel of content.
- Blocks can be escaped by having a space before `:::` at start of line, such as ` ::: .block-red` will not be parsed as block.
- An HTML element name (`section`, `ul`, `h2`, `figure`, ...) is emitted as that element. Other names are CSS classes on a `div`. `pre`/`raw` stay unparsed; `note`, `columns`, `code`, and `table` keep their own handling.
- You can use `::: tag` nested inside \`\`\` block at same indentation level but otherwise must be correctly indented.
- Bullet points are hard to stylize, so use `::: ul/ol` blocks to create lists with custom styles and in side have `::: li` blocks for each item.
  e.g. a per item marker can be added using `::: li list-style="'👉'" > item text` besides all other CSS styles, or a `data-marker` attribute directly.

::: table 1 4 caption-side=top bg3=#8988
    This table, itself created with a `::: table` block, lists common block types and their usage.
    Each of these blocks can have additional CSS classes and properties, besides the limited set shown below.
    
    | Block Syntax                  | Description                                                                                                 |
    |:----------------------------- |:----------------------------------------------------------------------------------------------------------- |
    | `::: raw/pre`                 | Raw text or preformatted text, no markdown parsing. Use `raw` or `pre` as first word in block.              |
    | `::: code [focused lines]`    | Code block with syntax highlighting, parameters are passed to highlight function. Use `code.inline` and `code.collapsed` for specific view. |
    | `::: tag classes css_props / attrs` | An HTML element name is that element (`section`, `ul`, `h2`, `center`, `custom-element`, ...). Any name starting with . is a CSS class on a `div`. |
    | `::: columns [widths]`        | Create columns with relative widths, e.g. `columns 4 6` for 40% and 60% width. This is display mode (no incremental frames). The columns separator is `--`. |
    | `::: columns.paused [widths]` | Create columns with paused incremental reveal. Use `++` inside columns to split row steps; use `++` before the block to isolate previous content from the first reveal step. The columns separator is `--`. |
    | `::: columns.inline [widths]` | Create inline columns with relative widths, e.g. `columns.inline 4 6` for 40% and 60% width. This block does not support incremental reveal and `--` separator is optional (but superceded if used) because distinct text blocks are automatically considered columns. |
    | `::: steps [parameters]`      | Create a steps block for inplace incremental reveal of content like animation frames. Use `--` to separate steps within the block. See ` Slides.steps` for more details. |
    | `::: md-[before,after,var_name] [focused lines]` | Parse markdown in the block, with showing source code at before or after or assign a variable name and use as `\%{{md-var_name}}`. Use `md-[name].inline` and `md-[name].collapsed` for specific view. |
    | `::: table [col widths]`      | Create a table with optional column widths, e.g. `::: table 1 2` for 33% and 66% width. Use `caption-side=top/bottom` to place caption on top/bottom.|
    | `::: note.mode`               | Create a note block with specific mode, e.g. `note.tip`, `note.warn`, `note.info` (with `head="custom header"` to tweek header text) or use `head` function with `mode` parameter in general to use the header text anywhere. |
    | `::: display css_classes`     | Create a block with specific CSS classes forcing display mode, it can break dom flow, but usefull to embed widget variables under blocks. |
    | `::: frozen`                  | Create a frozen block to encapsulate content and prevent breaking indentation and parsing in markdown. Multiline content from f-strings output can be safely included. |

::: details
    ::: summary > Important Notes on `md-` and `code` blocks
    - Variable created with `md-var_name` can be used anywhere in markdown using variable syntax `\%{{md-var_name}}` to display source code.
    - `md-[position or variable]` accepts same parameters as `code` block for syntax highlighting and only accessible within current markdown parsing context.
    - Both `code` and `md-var` blocks support attribute access such as `::: code.[collapsed, inline, raw, ... ]` to show selected view, but having these attributes on `md-var` later in variable usage is more flexible.
    You can also use `::: code 1 3` to focus on specific lines based on index 1 in markdown unlike Python.
--

**Layouts**{{.text-big}}

Inline Columns
: Inline columns can be added by using `::: columns.inline` directive and can have one-liner content on their own line after `>` separator.
Note that if `:::` block is inside inline functions, `>` must be escaped for correct parsing and it will be available back to block body before block's own parsing time.
One-liner content (after `>` or single line in body) can be separated by `|` character to create multiple columns, e.g. `::: columns.inline 1 1 1 > Column A | Column B | Column C`.

Block Columns
: You can create block columns using `::: columns` syntax. They also support `..` on their own line but it is discouraged because they are blocks and should look like blocks.
Column separator is double minus `--` for `::: columns`/`::: columns.paused` and it's optional for `::: columns.inline` where distinct content blocks are automatically resolved per column, but `--` can be used for explicit separation and it is superceded if used.
Use `::: columns.paused` and `++` inside for frame-based reveal, `::: columns` for static block columns, or Python-side `steps(...)` for slider-based step transitions.
Use `++` before `::: columns.paused` to separate previous content from first column reveal.

```md-before
::: columns.inline 6 1 4 block-blue 
: border="1px dashed red"
    ::: .block-red
        - `::: columns.paused` maps to `write(..., paused=True)` and reveals content incrementally when `++` is used inside the block.
        - `::: columns` maps to `write(..., paused=False)` and is static display mode.
        - children inside `columns.inline` pick relative width from parent's `columns.inline` block.
          Children should be visually blocks themselves like headings, paragraphs, lists etc or wrapped in `::: tag` to make them obvious 
          blocks like this one or use `--` separator to create explicit columns.
        - CSS classes and attributes can be used to style columns besides relative widths.
        - Single line content with '|' inline separator is supported for short content, even single line in columns body, e.g.
        ::: columns.inline 1 1 1 > Column A | Column B | Column C
    
    ::: .block-blue border="1px solid red" > [alert! inline [color! block text /] /]
    
    ::: ul block-yellow border="2px solid orange" list-style=disc
        ::: li list-style="'👉'" 
            Top level `columns` is necessary to create columns or use simple block with `display=flex`.
            and `--` separator is used between columns.
        <li data-marker=ℹ️> Indentation is important, so use tabs or spaces consistently.</li>
        ::: li > This follows disc marker from parent `ul` block.
```

--

**Code Display**{{.text-big}}

Inline Code
: Inline code can be highlighted using syntax [alert! [code\! import numpy as np \/] /] → [code! import numpy as np /].

Code Blocks
: Use standard markdown fenced code blocks or `::: code ` blocks for syntax highlighting.

```md-src
::: columns
    ::: column block-green
        %{{md-src}}
    --
    ::: column block-red
        ```python
        print('Hello, I was highlighted from a code block!')
        ```
        ::: code 2 language=bash name=Shell lineno=False style=vim
            echo "Hello, I was highlighted from a code block!"
            ls -l | grep ".py" | wc -l
``` 

```md-src
::: details
    ::: summary > Click to see important notes on code blocks 
    - In ` ::: code ` block, you need to set parameters that are passed to `code` function, such as `language`, `name`, `lineno`, `css_class`, etc.
    - The \`\`\` code block does act like `::: code ` block and supports same parameters.
    - You can focus on specific lines in code blocks using line numbers (1-based) such as `::: code 2 4 5` to focus on lines 2, 4 and 5 visually. 
    - You can also use `::: code.collapsed` or `::: code.inline` to show collapsed or inline view of code block respectively.
    %{{md-src.collapsed}}
```

--

**Variables Substitution**{{.text-big}}

Variables from Python code can be embedded directly into Markdown.

**Basic Usage**
: - **Syntax**: Use [alert! \%{{variable}} /] to display a variable which is lazily resolved and safely escaped from markdown parsing.
- **Formatting**: Apply formatting using [alert! \%{{variable:format_spec}} /] or conversions with [alert! \%{{variable!conversion}} /]. This works like Python's `str.format` method.
- **Notebook Display**: To render an object as it would appear in a notebook output cell, use [alert! \%{{variable:nb}} /]. This is useful for complex objects like plots.
- For custom objects, it's better to use `Slides.serializer` to define their HTML representation, which allows them to be displayed correctly in place with such as `\%{{fig}}`. 
  Using `\%{{fig:nb}}` might show the object at the end of the slide.

**Variable Scope & Updates**
: - **Live Updates**: Variables are automatically updated in your slides when their values change in the notebook if not held inside `Slide[number,].vars` deepest scope.
- **Scope Resolution**: Variables are resolved from per-slide variables (set by `build` or `Slide.vars.update`), then from the notebook's global scope if a slide is built purely from markdown.
    In functions which take markdown string such as `write`, `html`, variables are taken from notebook's global scope only. Use `xmd.pack` to encapsulate variables from local scopes.
- **Forcing Updates**: You can force a refresh of variables on a specific slide using [code! Slide[number,].vars.update(**kwargs) /]. This is also useful for setting unique variable values on different slides.
- **Attribute/Index Access**: When using expressions like `\%{{var.attr}}` or `\%{{var['key']}}`, the output will only update if the base variable `var` itself is reassigned.

**Important Notes**
: - Use unique variable names for each slide to prevent unintended updates.
- Widgets and objects using `:nb` are only displayed correctly in the first level of nested blocks.
- The [alert! \%{{variable:nb}} /] formatter can sometimes disrupt the document flow if used inside elements like headings. 
  It's safest to use it on its own line or within a paragraph.
- Widgets behave same with or without `:nb` format spec. 
- Formatting is done using `str.format` method, so f-string like literal expressions are not supported.
    
--

```frozen 
{xmd.funcs}
```

Inline functions can be nested:

::: columns 1 3
    ```md-src
    [color! : "skyblue" .. [alert! Alert /] &larr; inside colored text! /]
    ```
    --
    %{{md-src.inline}}

--
**General Syntax**{{.text-big}}

- Avoid using f-strings for content that will be parsed as markdown as it can break indentation and formatting. Use `Slides.src` and `xmd.pack` or `f"""\n::: frozen\n  {{var}}\n"""` instead for proper variables handling.
- Use [alert! [load\! markdown_file.md \..  start:optional, end:optional \/] /] to include a file in markdown format. Nested loading is not supported.
- Use [alert! [fa\! icon_name \/] /] to add FontAwesome icons, e.g. [fa\! arrow-right \/] → [fa! arrow-right /], [fa\! check .. "green" \/] → [fa! check .. "green" /] etc.
- Assign a unique id to slide using `[uid\! key \/]` and use `key` in `link` function to jump to that target. Use `Slides.link` for more details.
- Use syntax `[link\! : "target_key", "Jump to slide" \/]` to jump between slides. See `Slides.link` for more details.
- Cells in markdown table can be spanned to multiple rows/columns by attributes `| cell text \{{: rowspan="2" colspan="1"}}|` inside a cell, should be a space bewteen text and attributes.
- Escape a backtick with backslash, i.e. [alert! \\` → \` /], other escape characters are [code! {" ".join(xmd.esc_chars)} .. "markdown" /]. In Python >=3.12, you need to make escape strings raw, including the use of $ \LaTeX $ and re module.
- Use html entities for special characters, e.g. `&rarr;` →, `&larr;` ←, `&uarr;` ↑, `&darr;` ↓, `&harr;` ↔, `&udarr;` ⇅, `&lArr;` ⇐, `&rArr;` ⇒, `&uArr;` ⇑, `&dArr;` ⇓, `&hArr;` ⇔ etc.
- Use `sub` and `sup` functions for subscript and superscript respectively, e.g. H[sub!2/]O, E = mc[sup!2/].
- See `Slides.css_styles` for available CSS classes to use in markdown blocks and other places.
- Slide width/height in container query units can be used in functions/blocks that accept `width`/`height`, e.g. `[image\!..., width='50cqw' \/]` will span half the slide width.
- See `Slides.css_animations` for available CSS animation classes to use in markdown blocks and other places.
- Definition list syntax:
```md-src
::: columns
    %{{md-src.inline}}
    --
    Item 1 Header
    : [tag! 1/] Item 1 &rarr; details [sup!1/]
    Item 2 Header
    : [tag! 2/] Item 2 &rarr; details [sub!2/]
```

**Extending Syntax**{{.text-big}}

::: .block-red 
    - You can use `Slides.xmd.extensions` to extend additional syntax using Markdown extensions such as 
        [markdown extensions](https://python-markdown.github.io/extensions/) and 
        [PyMdown-Extensions](https://facelessuser.github.io/pymdown-extensions/).
    - These markdown extensions are inluded by default [code! {_md_extensions} /].
    - You can serialize custom python objects to HTML using `Slides.serializer` function. Having a 
        ` __format__ ` method in your class enables to use {{obj}} syntax in python formatting and \%{{obj}} in extended Markdown.
'''

css_animations = '''
## 🎬 IPySlides Content Animations

--

All animations are **fully composable** - combine multiple animation classes to create complex effects! Use `anim-group` on a parent container to apply staggered animations to all children.

- Python functions accepting `css_class` parameter can use these animation classes directly, such as `Slide.write(..., css_class='anim-slide-left anim-zoom')` and tweak variables if `**css_props` parameter is available.
- You can used `Slides.run_animation` on demand with optional selector to target specific elements on slide after they are built. `dashlab` integration automatically runs animations after content inside changes.

Animation Class        | Description                                                                                                 | Effective Variables (`--time: 0.6s`, `--delay: 0s` for all)
:----------------------|:------------------------------------------------------------------------------------------------------------|:-------------------------------------------
`anim-appear`          | Simple fade-in effect. {: .anim-appear}                                                                     | None (only `--time`, `--delay`)
`anim-slide-[direction]` | Slide in from specified direction: `left`, `right`, `up`, `down`, `tl`, `tr`, `bl`, `br`. {: .anim-slide-up} | `--distance`: CSS length (default: 120px)
`anim-wipe-[direction]` | Wipe/reveal from edge: `left`, `right`, `up`, `down`. Linear clip-path reveal. | None (only `--time`)
`anim-iris`           | Circular reveal (camera iris/aperture effect). Center customizable via `--origin`. {: .anim-iris} | `--origin`: Position as "X Y" (default: "50% 50%").
`anim-zoom` / `anim-zoom-[x,y]` | Zoom in effect, optionally specify axis: `x` or `y`. Respects `--origin`. {: .anim-zoom-x} | `--scale`: Number (default: 0.5)
`anim-rotate`         | Rotate in effect. Respects `--origin`. {: .anim-rotate} | `--angle`: CSS angle (default: 180deg)
`anim-spin`           | Spin in with 2x rotation + scale. Respects `--origin`. {: .anim-spin} | `--scale`, `--angle`
`anim-skew-[left,right]` | Skew in to left or right. {: .anim-skew-left} | `--distance`, `--skew`: angle (default: 20deg)
`anim-blur`           | Blur in effect. {: .anim-blur} | `--blur`: CSS length (default: 10px)
`anim-brighten`       | Brighten from dark + blur. {: .anim-brighten} | `--blur`: CSS length (default: 10px)
`anim-flip-x` / `anim-flip-x-reverse` | 3D flip on horizontal axis. Respects `--origin`. {: .anim-flip-x} | `--perspective`: CSS length (default: 800px)
`anim-flip-y` / `anim-flip-y-reverse` | 3D flip on vertical axis. Respects `--origin`. {: .anim-flip-y} | `--perspective`: CSS length (default: 800px)
`anim-perspective-[direction]` | 3D perspective from: `up`, `down`, `left`, `right`. {: .anim-perspective-up} | `--perspective`, `--distance`
`anim-bounce`         | Bouncy entrance with slide + scale. {: .anim-bounce} | `--distance`, `--scale`
`anim-swing`          | Swing from anchor. Respects `--origin`. {: .anim-swing} | `--scale`, `--origin` (e.g., "top center")
`anim-elastic`        | Elastic bounce timing. {: .anim-elastic} | `--scale`
`anim-kf`             | Run user-defined `@keyframes` with animation lifecycle/stagger support. {: .anim-kf --kf-name=pulsePop} | `--kf-name` (required), `--kf-time`, `--kf-delay`, `--kf-ease`, `--kf-fill`, `--kf-count`, `--kf-direction`
`anim-group`          | **Power mode!** Applies staggered animations to all children. | All variables + auto stagger (sine curve)

### 🎨 Global Variables (Customizable)
- Add on children of `anim-group` or individual animated elements to tweak animation effects.
- You can set these via calculating in python systimatically for multiple elements and pass through variables embeding.

Variable | Default | Description
:--------|:--------|:-----------
`--time` | 0.6s | Animation duration
`--distance` | 120px | Translation distance for slides
`--angle` | 180deg | Rotation angle
`--scale` | 0.5 | Scale factor (0-1)
`--blur` | 10px | Blur intensity
`--perspective` | 800px | 3D perspective depth
`--skew` | 20deg | Skew angle
`--origin` | 50% 50% | **Universal origin** for transform-origin and iris center. Can add per item in `anim-group` like any other CSS property.
`--delay` | 0s | Individual delay automatically calculated from sine curve (use on specific elements)
`--kf-name` | none | Name of user-defined `@keyframes` used by `.anim-kf`.
`--kf-time` | `var(--time)` | Duration for `.anim-kf`.
`--kf-delay` | `var(--delay)` | Delay for `.anim-kf`.
`--kf-ease` | ease | Timing function for `.anim-kf`.
`--kf-fill` | both | Fill mode for `.anim-kf`.
`--kf-count` | 1 | Iteration count for `.anim-kf`.
`--kf-direction` | normal | Animation direction for `.anim-kf`.

--

### 💡 Usage Examples

**Basic Animations**
```md-after
::: .block anim-slide-up
    Slides up from bottom

::: .block anim-iris
    Opens like camera iris from center

::: .block anim-wipe-left
    Wipes in from right edge
```

**Composable Animations** (Stack Multiple!)
```md-after
::: .block anim-slide-left anim-rotate anim-zoom
    Slides, rotates, and zooms at once!

::: .block anim-blur anim-brighten anim-slide-up
    Fades in with blur from dark

::: .block anim-iris anim-zoom --origin="0% 0%"
    Iris opens from top-left corner while zooming!
```

--

**Custom Variables**
```md-after
::: .block anim-slide-up anim-zoom --distance=200px --scale=0.2 --time=1s
    Custom distance, scale, and timing!

::: .block anim-iris --origin="100% 100%"
    Iris opens from bottom-right corner

::: .block anim-rotate --origin="left center" --angle=360deg
    Rotates 360° around left edge
```

**Custom Keyframes**
```md-after
Define `@keyframes` in Slides.css(...) or in a notebook cell.
::: .block anim-kf --kf-name=pulsePop --kf-time=900ms --kf-ease=ease-out
    Plays user-defined `@keyframes` `pulsePop` with nav/parts animation lifecycle.
```

**🌟 Power Mode: `anim-group`** (Staggered Animations)
```md-after
::: ul anim-group anim-slide-left anim-zoom
    ::: li > Item 1 (0ms delay)
    ::: li > Item 2 (~84ms delay)
    ::: li > Item 3 (~188ms delay)
    ::: li > Item 4 (~295ms delay)
    // Delays follow smooth sine curve: 100ms per 10 items
```

--

**Per Item Origins** (Dynamic Effects)
```md-after
::: ul anim-group anim-iris anim-rotate
    ::: li --origin="33% 50%" > Each item opens from different origin
    ::: li --origin="50% 50%" > With rotation
    ::: li --origin="67% 50%" > Staggered naturally
```

**Advanced Combinations**
```md-after.collapsed
::: columns.inline anim-group
    ::: .block anim-slide-left border="1px solid red" padding="10px"
        Slide in from left
    ::: .block anim-zoom border="1px solid green" padding="10px"
        Zoom in
    ::: .block anim-rotate --angle=60deg border="1px solid blue" padding="10px"
        Rotate 60°
    ::: .block anim-slide-up anim-zoom border="1px solid orange" padding="10px"
        Slide up + Zoom

::: .block-red anim-elastic anim-blur --blur=20px
    Elastic bounce with heavy blur!

::: .block anim-flip-x anim-zoom --origin="center bottom"
    Flips up from bottom while zooming!
```

--

### ✨ Key Features

- ✅ **Fully Composable** - Mix any animations by stacking classes
- ✅ **Universal `--origin`** - Controls transform-origin AND iris center position
- ✅ **No order dependency** - `anim-zoom anim-rotate` = `anim-rotate anim-zoom`
- ✅ **Smart stagger** - `anim-group` auto-calculates delays with sine curve (100ms/10 items)
- ✅ **Per item positioning** - Use `--origin` per item on children of `anim-group` for dynamic effects
- ✅ **Print-friendly** - All animations visible in print/PDF mode
- ✅ **No reverse animation** - Instantly visible on backward navigation
- ✅ **Easy customization** - Override any variable inline or globally

### 🎯 Pro Tips

1. **Combine wisely**: `anim-slide-up anim-zoom anim-rotate` creates dramatic entrances
2. **Use `anim-group` for lists**: Automatically staggers children for smooth reveals
3. **Control origin**: Set `--origin` to change rotation/zoom/iris center point
5. **Test combinations**: 27+ base animations = **1000+ possible combinations!**
6. **Timing matters**: Adjust `--time` for slower/faster effects
7. **Iris from corners**: Use `--origin: 0% 0%` or `100% 100%` for dramatic reveals

**The power is in composition!** 🚀
'''