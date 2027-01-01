from collections.abc import Callable
from uuid import uuid4


def register_user(
    email: str,
    save_user: Callable[[str], None],
    send_welcome_email: Callable[[str, str], None],
) -> None:
    save_user(email)
    key = str(uuid4())
    try:
        send_welcome_email(email, key)
    except TimeoutError:
        send_welcome_email(email, key)
