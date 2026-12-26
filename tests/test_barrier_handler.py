import pytest
from src.main.python.lab3.defense.barrier_handler import BarrierHandler
from src.main.python.lab3.defense.damage import Damage


@pytest.mark.parametrize("incoming, absorbed, remaining", [
    (0, 0, 0),      # нулевой урон
    (10, 10, 0),    # урон меньше прочности (барьер 30)
    (30, 30, 0),    # урон равен прочности
    (40, 30, 10),   # урон больше прочности
])
def test_handles_damage_boundaries(incoming, absorbed, remaining):
    barrier = BarrierHandler(30)
    damage = Damage(incoming)

    barrier.handle(damage)

    assert damage.absorbed == absorbed
    assert damage.amount == remaining


def test_spends_capacity_across_hits():
    barrier = BarrierHandler(30)
    first = Damage(20)
    second = Damage(20)
    third = Damage(20)

    barrier.handle(first)
    barrier.handle(second)
    barrier.handle(third)

    assert first.absorbed == 20
    assert first.amount == 0

    assert second.absorbed == 10
    assert second.amount == 10

    assert third.absorbed == 0
    assert third.amount == 20