import shutil

from conftest import ROOT, run_notebook

NB = "airline_check_in_system.ipynb"


def run(tmp_path, *inputs):
    shutil.copy(ROOT / "passengers.txt", tmp_path)
    out = run_notebook(NB, list(inputs), workdir=tmp_path)
    records = [l.split(",") for l in (tmp_path / "passengers.txt").read_text().splitlines() if l.strip()]
    return out, records


def test_sample_flow(tmp_path):
    out, records = run(tmp_path, "Michael", "14B", "Daniel")
    assert "Check-in successful for Daniel!" in out
    assert "Checked In : 3" in out
    assert "Pending    : 3" in out
    assert ["Daniel", "13A", "Checked In"] in records
    assert records[-1] == ["Michael", "14B", "Pending"]
    assert len(records) == 6


def test_unknown_passenger(tmp_path):
    out, records = run(tmp_path, "Michael", "14B", "Nobody")
    assert 'Passenger "Nobody" not found.' in out
    assert "Checked In : 2" in out
    assert "Pending    : 4" in out
    assert len(records) == 6


def test_new_passenger_can_check_in(tmp_path):
    out, records = run(tmp_path, "Zara", "15C", "Zara")
    assert records[-1] == ["Zara", "15C", "Checked In"]


def test_name_match_is_exact(tmp_path):
    out, _ = run(tmp_path, "Michael", "14B", "daniel")
    assert 'Passenger "daniel" not found.' in out
