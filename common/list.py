from typing import Any, Callable, Iterable, TypeVar

from pydantic import BaseModel

T = TypeVar("T", bound=BaseModel)


# 封装一个函数：从列表中找出第一个匹配的元素
# def first(iterable: Iterable, predicate: Callable, default: Any = None):
def first(
    iterable: Iterable[T], predicate: Callable[[T], bool], default: Any = None
) -> T | None:
    return next(filter(predicate, iterable), default)
