from src.netcaprisk.report import dos_sweep


def test_dos_sweep_basic():
    rep = dos_sweep(200, 200, 100, [1, 50], warn_threshold=0.10)
    assert rep["scenario"] == "dos_sweep"
    assert rep["results"][0]["N_flows"] == 1
    assert rep["results"][1]["N_flows"] == 50


def test_dos_sweep_flags():
    rep = dos_sweep(200, 200, 100, [100], warn_threshold=0.10)
    r = rep["results"][0]
    assert "low_headroom" in r["risk"]


def test_idle_link_is_not_dos_prone():
    rep = dos_sweep(10, 10, 1000, [1])
    r = rep["results"][0]
    assert r["severity"] == "OK"
    assert r["risk"] == []


def test_crowded_link_is_dos_prone():
    rep = dos_sweep(100, 100, 1000, [50])
    assert rep["results"][0]["risk"] == ["low_headroom", "dos_prone"]
