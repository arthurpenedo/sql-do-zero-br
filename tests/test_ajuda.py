import pytest

from sql_do_zero.cli import main
from sql_do_zero.exercicios import EXERCICIOS


def test_ajuda_cita_o_total_real_de_exercicios(capsys):
    with pytest.raises(SystemExit) as e:
        main(["--help"])
    assert e.value.code == 0
    assert f"{len(EXERCICIOS)} exercícios" in capsys.readouterr().out
