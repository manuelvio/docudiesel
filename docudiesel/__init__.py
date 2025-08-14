#!/usr/bin/env python3
""" Base class, to be further specialized, for DSL definition  

MIT License

Copyright (c) 2022 Manuel Vio

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

"""

__author__ = "Manuel Vio"
__contact__ = "manuelvio74@gmail.com"
__copyright__ = "Copyright 2022, Manuel Vio"
__date__ = "2022/10/23"
__deprecated__ = False
__license__ = "MIT"
__version__ = "0.0.1"

import contextvars
import uuid
from abc import ABC, abstractmethod
from typing import Dict

__section = contextvars.ContextVar("section")


class BaseSection(ABC):

    def __init__(self, *contents, **attrs: Dict):
        self._uid = uuid.uuid4()
        self.contents = contents
        self._attrs = {}
        self._next = None
        self._previous = None
        self._subgroups = []

        self._attrs.update(attrs)

        self._parent = get_section()
        if self._parent:
            self._parent.add_subgroup(self)

    @abstractmethod
    def _render(self):
        print(self)
        for subgroup in self._subgroups:
            subgroup._render()

    def __repr__(self):
        _name = self.__class__.__name__
        return f"<{self._renderer}.{self._type}.{_name}({self._uid})@{self.depth}:{self.index}>"

    def __or__(self, other):
        self._next = other
        other._previous = self
        return other

    def __enter__(self):
        set_section(self)
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        if self._parent is None:
            self._render()
        # remove_section()

    def add_subgroup(self, group):
        self._subgroups.append(group)

    @property
    def depth(self):
        result = 0
        ancestor = self._parent
        while ancestor is not None:
            result = result + 1
            ancestor = ancestor._parent
        return result

    @property
    def index(self):
        pos = 0
        previous = self._previous
        while previous is not None:
            pos = pos + 1
            previous = previous._previous
        return pos

    @property
    def group(self):
        if (self._next):
            return [self] + self._next.group
        else:
            return [self]


def get_section() -> BaseSection | None:
    try:
        return __section.get()
    except LookupError:
        return None


def set_section(group: BaseSection):
    __section.set(group)


def remove_section():
    __section.set(None)
