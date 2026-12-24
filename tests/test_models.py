import pytest

from src.netcaprisk.models import (
    bottleneck_info,
    effective_link_rates,
    end_to_end_throughput,
    per_flow_throughput_shared_backbone,
)


def test_throughput_is_limited_by_the_slowest_link():
    assert end_to_end_throughput(50, [100, 20, 80]) == 20


def test_throughput_is_limited_by_the_sender_when_links_are_faster():
    assert end_to_end_throughput(10, [100, 20, 80]) == 10


def test_bottleneck_reports_the_named_link():
    assert bottleneck_info(50, [100, 20, 80], ["a", "b", "c"]) == (20, "link b")


def test_backbone_is_shared_equally_between_flows():
    assert per_flow_throughput_shared_backbone(200, 200, 100, 50) == 2


def test_zero_flows_is_rejected():
    with pytest.raises(ValueError):
        per_flow_throughput_shared_backbone(200, 200, 100, 0)


def test_efficiency_above_one_is_rejected():
    with pytest.raises(ValueError):
        effective_link_rates([100], [1.5])
