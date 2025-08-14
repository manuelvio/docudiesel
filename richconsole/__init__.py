from typing import Dict
from itertools import groupby
from rich.console import Console, Group
from rich.columns import Columns
from rich.terminal_theme import MONOKAI, DIMMED_MONOKAI
from rich.text import Text
from rich.padding import Padding
from rich import print
import contextvars
from docudiesel import BaseSection

__console = contextvars.ContextVar("console")
_RENDERER = "richconsole"
_TYPE = "simple"


def getconsole():
    try:
        return __console.get()
    except LookupError:
        return None


def setconsole(console):
    __console.set(console)


class _Document(BaseSection):
    
    _renderer = _RENDERER
    _type = _TYPE
    
    def __init__(self, *contents, **attrs: Dict):
        super().__init__(*contents, **attrs)
        self._width = attrs.get('width', self._width)
        self.console = Console(width=self._width, record=True)


    def __enter__(self):
        super().__enter__()
        setconsole(self.console)
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        super().__exit__(exc_type, exc_value, traceback)
        self.console.save_svg("resume.svg", theme=DIMMED_MONOKAI)
        setconsole(None)
    
    def _render(self):
        for subgroup in self._subgroups:
            subgroup._render()


class _Section(BaseSection):

    _renderer = _RENDERER
    _type = _TYPE
    _padding = 0
    _margin = 0
    
    def __init__(self, *contents, **attrs: Dict):
        super().__init__(*contents, **attrs)

    def __exit__(self, exc_type, exc_value, traceback):
        super().__exit__(exc_type, exc_value, traceback)

    def _render(self):
        if isinstance(self._margin, int):
            for _ in range(self._margin): getconsole().print("\n")
        elif isinstance(self._margin, tuple) and len(self._margin) == 2:
            for _ in range(self._margin[0]): getconsole().print("\n")
        
        if self._label is not None:
            getconsole().print(f"[underline]{self._label}[/]:")
        
        heads = [par for par in self._subgroups if par.index == 0]
        for paragraph in heads:
            if paragraph._next:
                if isinstance(self._padding, int):
                    col_width = ((self._parent._width - (2 * self._padding)) // len(paragraph.group))-1
                elif isinstance(self._padding, tuple) and len(self._padding) == 2:
                    col_width = ((self._parent._width - (2 * self._padding[1])) // len(paragraph.group))-1
                elif isinstance(self._padding, tuple) and len(self._padding) == 4:
                    col_width = ((self._parent._width - (self._padding[1] + self._padding[3])) // len(paragraph.group))-1

                columns = Columns([par_group._render() for par_group in paragraph.group], width=col_width)
                getconsole().print(Padding(columns, self._padding))
            else:
                content = paragraph._render()
                if content:
                    getconsole().print(Padding(content, self._padding), justify=paragraph._justify)

        if isinstance(self._margin, int):
            for _ in range(self._margin): getconsole().print("\n")
        elif isinstance(self._margin, tuple) and len(self._margin) == 2:
            for _ in range(self._margin[1]): getconsole().print("\n")

    def _get_paragraphs(self):
        for paragraph in self._subgroups:
            yield paragraph._render()


class _Paragraph(BaseSection):

    _renderer = _RENDERER
    _type = _TYPE
    _template = "[bold cyan]{self._label}[/]: [bold dim cyan]{self.contents[0]}[/]"
    _justify = "default"
    _padding = 0

    def __init__(self, *contents, **attrs: Dict):
        super().__init__(*contents, **attrs)

    def _render(self):
        return Padding(Text.from_markup(self._template.format(**(locals()| self._attrs)), justify=self._justify), self._padding)
        

class _TagsParagraph(BaseSection):

    _renderer = _RENDERER
    _type = _TYPE
    _template = "[bold white on magenta]{content}[/]"
    _justify = "default"
    _padding = 0

    def __init__(self, *contents, **attrs: Dict):
        super().__init__(*contents, **attrs)

    def _render(self):
        return Group(*[Text.from_markup(self._template.format(**locals()), justify=self._justify, end=" ", overflow="fold") for content in self.contents])


class _ListParagraph(BaseSection):

    _renderer = _RENDERER
    _type = _TYPE
    _template = ":sparkle: {content}"
    _justify = "default"
    _padding = 0

    def __init__(self, *contents, **attrs: Dict):
        super().__init__(*contents, **attrs)

    def _render(self):
        return Padding(Group(*[Text.from_markup(self._template.format(**locals()), justify=self._justify, end="\n") for content in self.contents]), self._padding)
