from unittest.mock import create_autospec, patch
from src.main.python.lab3.core.dice import Dice
from src.main.python.lab3.defense.damage import Damage
from src.main.python.lab3.defense.damage_handler import DamageHandler
from src.main.python.lab3.defense.evasion_handler import EvasionHandler


def test_evades_and_stops_chain():
    dice_mock = create_autospec(Dice, instance=True)
    dice_mock.chance.return_value = True

    next_handler_mock = create_autospec(DamageHandler, instance=True)

    handler = EvasionHandler(0.3)
    handler.set_next(next_handler_mock)
    damage = Damage(40)

    with patch("src.main.python.lab3.defense.evasion_handler.Dice", return_value=dice_mock):
        handler.handle(damage)

    assert damage.amount == 0
    assert damage.evaded is True
    dice_mock.chance.assert_called_once_with(0.3)
    assert next_handler_mock.mock_calls == []  # Список вызовов пуст


def test_forwards_damage_when_roll_fails():
    dice_mock = create_autospec(Dice, instance=True)
    dice_mock.chance.return_value = False
    next_handler_mock = create_autospec(DamageHandler, instance=True)

    handler = EvasionHandler(0.3)
    handler.set_next(next_handler_mock)
    damage = Damage(40)

    with patch("src.main.python.lab3.defense.evasion_handler.Dice", return_value=dice_mock):
        handler.handle(damage)

    assert damage.amount == 40
    assert damage.evaded is False
    next_handler_mock.handle.assert_called_once_with(damage)