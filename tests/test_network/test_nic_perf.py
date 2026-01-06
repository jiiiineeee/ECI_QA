import pytest

MAX_CAPACITY = 5
TARGET_P95 = 2000
TARGET_ERR = 1.0

def test_nic_load_performance(jmeter_runner):
    res = jmeter_runner("1_LOAD", int(MAX_CAPACITY * 0.8), 60, 60, jmx_name="network_interface.jmx")
    assert res['err'] < 1.0, f"에러율 초과: {res['err']}%"
    assert res['p95'] < 2000, f"P95 응답시간 초과: {res['p95']}ms"

def test_nic_stress_performance(jmeter_runner):
    users = int(MAX_CAPACITY * 1.1)
    res = jmeter_runner(f"2_STRESS_{int(100)}%", users, 100, 30)
    assert res['err'] < 1.0, f"에러율 초과: {res['err']}%"
    assert res['p95'] < 2000, f"P95 응답시간 초과: {res['p95']}ms"
def test_nic_soak_performance(jmeter_runner):
    users = int(MAX_CAPACITY * 0.6)
    res = jmeter_runner("3_SOAK", users, 10, 300)
    assert res['err'] < 1.0, f"에러율 초과: {res['err']}%"
    assert res['p95'] < 2000, f"P95 응답시간 초과: {res['p95']}ms"

def test_nic_spike_performance(jmeter_runner):
    res = jmeter_runner("4_SPIKE", MAX_CAPACITY, 1, 30)
    assert res['err'] < 1.0, f"에러율 초과: {res['err']}%"
    assert res['p95'] < 2000, f"P95 응답시간 초과: {res['p95']}ms"

def test_nic_capacity_performance(jmeter_runner):
    res = jmeter_runner("5_CAPACITY", MAX_CAPACITY, 120, 60)
    assert res['err'] < 1.0, f"에러율 초과: {res['err']}%"
    assert res['p95'] < 2000, f"P95 응답시간 초과: {res['p95']}ms"