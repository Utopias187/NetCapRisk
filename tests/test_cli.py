import json

import pytest

from src.netcaprisk.cli import main


def test_single_prints_json_with_the_bottleneck(capsys):
    main(["single", "--rs", "50", "--links", "100", "20", "80", "--json"])

    report = json.loads(capsys.readouterr().out)

    assert report["throughput_mbps"] == 20
    assert report["bottleneck"] == "link 1"


def test_assess_reads_the_sample_config(capsys):
    main(["assess", "--input", "examples/sample_config.json", "--json"])

    report = json.loads(capsys.readouterr().out)

    assert set(report["results"]) == {"single_path", "fair_share", "effective_links"}


def test_missing_command_exits_with_an_error():
    with pytest.raises(SystemExit) as error:
        main([])

    assert error.value.code == 2


@pytest.mark.parametrize(
    "argv",
    [
        ["dos", "--rs", "1", "--rc", "1", "--backbone", "1", "--N", "0"],
        ["assess", "--input", "missing.json"],
        ["assess", "--input", "README.md"],
    ],
)
def test_bad_input_prints_a_short_error(argv, capsys):
    with pytest.raises(SystemExit) as error:
        main(argv)

    assert error.value.code == 2
    assert "netcaprisk: error:" in capsys.readouterr().err


def test_config_missing_a_setting_prints_its_name(tmp_path, capsys):
    config = tmp_path / "config.json"
    config.write_text('{"single_path": {"links_mbps": [1]}}')

    with pytest.raises(SystemExit):
        main(["assess", "--input", str(config)])

    assert "missing setting 'rs_mbps'" in capsys.readouterr().err
