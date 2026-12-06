"""Constructor used from pinned garminconnect 0.3.11."""

from collections.abc import Callable
from enum import Enum

class Garmin:
    class ActivityDownloadFormat(Enum):
        ORIGINAL = 1

    def __init__(
        self,
        email: str | None = None,
        password: str | None = None,
        is_cn: bool = False,
        prompt_mfa: Callable[[], str] | None = None,
        return_on_mfa: bool = False,
        retry_attempts: int = 3,
        retry_min_wait: float = 1.0,
        retry_max_wait: float = 10.0,
        verify_login: bool = True,
    ) -> None: ...
