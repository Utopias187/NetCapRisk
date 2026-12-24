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
