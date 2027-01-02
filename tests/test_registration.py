from unittest.mock import ANY, Mock, call

import pytest

from registration import register_user


def test_registration_sends_one_welcome_email():
    save_user = Mock()
    send_welcome_email = Mock()

    register_user("ada@example.com", save_user, send_welcome_email)

    save_user.assert_called_once_with("ada@example.com")
    send_welcome_email.assert_called_once_with("ada@example.com", ANY)


def test_failed_save_does_not_send_welcome_email():
    save_user = Mock(side_effect=RuntimeError("Save failed"))
    send_welcome_email = Mock()

    with pytest.raises(RuntimeError, match="Save failed"):
        register_user("ada@example.com", save_user, send_welcome_email)

    send_welcome_email.assert_not_called()


def test_email_timeout_retries_once_with_same_key():
    email = "ada@example.com"
    save_user = Mock()
    send_welcome_email = Mock(side_effect=[TimeoutError(), None])

    register_user(email, save_user, send_welcome_email)

    save_user.assert_called_once_with(email)
    key = send_welcome_email.call_args_list[0].args[1]
    assert key
    assert send_welcome_email.call_args_list == [call(email, key), call(email, key)]


def test_second_timeout_propagates():
    save_user = Mock()
    send_welcome_email = Mock(side_effect=TimeoutError())

    with pytest.raises(TimeoutError):
        register_user("ada@example.com", save_user, send_welcome_email)

    save_user.assert_called_once_with("ada@example.com")
    assert send_welcome_email.call_count == 2
