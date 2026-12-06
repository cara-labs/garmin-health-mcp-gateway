"""Interface used from pinned fitdecode 0.11.0; frames retain vendor dynamic types."""

from collections.abc import Iterator
from os import PathLike
from types import TracebackType
from typing import Any, BinaryIO, ClassVar

__version__: str
FIT_FRAME_HEADER: int
FIT_FRAME_DATA: int

class CrcCheck:
    RAISE: ClassVar[CrcCheck]

class ErrorHandling:
    RAISE: ClassVar[ErrorHandling]

class FitReader:
    def __init__(
        self,
        fileish: str | PathLike[str] | BinaryIO,
        *,
        check_crc: CrcCheck,
        error_handling: ErrorHandling,
    ) -> None: ...
    def __enter__(self) -> FitReader: ...
    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None: ...
    def __iter__(self) -> Iterator[Any]: ...
