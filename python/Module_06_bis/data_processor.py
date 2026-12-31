# ########################################################################### #
#   shebang: 0                                                                #
#                                                          :::      ::::::::  #
#   data_processor.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/30 11:08:14 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/30 18:46:55 by fradiaz            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):

    def __init__(self) -> None:
        super().__init__()
        self.count: int = 0
        self._queue: list[tuple[int, str]] = []

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        try:
            rank, item = self._queue.pop(0)
            new_tuple: tuple[int, str] = (rank, item)
        except IndexError as exc:
            raise exc
        return new_tuple

class NumericProcessor(DataProcessor):

    def __init__(self) -> None:
        super().__init__()


    def _is_number(self, item: Any) -> bool:
        return not isinstance(item, bool) and isinstance(item, (int, float))


    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            return bool(data) and all(self._is_number(x) for x in data)
        return self._is_number(data)


    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        if isinstance(data, list):
            for uniq in data:
                self._queue.append((self.count, str(uniq)))
                self.count += 1
        else:
            self._queue.append((self.count, str(data)))
            self.count += 1


class TextProcessor(DataProcessor):


    def __init__(self) -> None:
        super().__init__()


    def _is_str(self, item: Any) -> bool:
        return not isinstance(item, bool) and isinstance(item, (str))


    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            return bool(data) and all(self._is_str(x) for x in data)
        return self._is_str(data)


    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper strins data")
        if isinstance(data, list):
            for uniq in data:
                self._queue.append((self.count, str(uniq)))
                self.count += 1
        else:
            self._queue.append((self.count, str(data)))
            self.count += 1


class LogProcessor(DataProcessor):


    def __init__(self) -> None:
        super().__init__()


    def _is_str(self, item: Any) -> bool:
        return not isinstance(item, bool) and isinstance(item, (str))


    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            return bool(data) and all(self._is_str(x) for x in data)
        return self._is_str(data)


    def ingest(self, data: dict[str, str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper strins data")
        if isinstance(data, list):
            for uniq in data:
                self._queue.append((self.count, str(uniq)))
                self.count += 1
        else:
            self._queue.append((self.count, str(data)))
            self.count += 1
