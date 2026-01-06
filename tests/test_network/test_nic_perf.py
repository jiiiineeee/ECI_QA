import pytest

def test_volume_load(jmeter_runner):
    res = jmeter_runner("VOLUME_LOAD", user_count=10, rampup=30, duration=60, jmx_name="storage_test.jmx")

    assert res['err'] < 1.0
    assert res['p95'] < 3000
    print(f"테스트 완료! 리포트 위치: {res['dir']}")

# def test_stress_performance(jmeter_runner, multiplier):
#     users = int(MAX_CAPACITY * multiplier)
#     res = jmeter_runner(f"2_STRESS_{int(multiplier*100)}%", users, 100, 30)
#     validate_res(res)

# def test_soak_performance(jmeter_runner):
#     users = int(MAX_CAPACITY * 0.6)
#     res = jmeter_runner("3_SOAK", users, 10, 300)
#     validate_res(res)

# def test_spike_performance(jmeter_runner):
#     res = jmeter_runner("4_SPIKE", MAX_CAPACITY, 1, 30)
#     validate_res(res)

# def test_capacity_performance(jmeter_runner):
#     res = jmeter_runner("5_CAPACITY", MAX_CAPACITY, 120, 60)
#     validate_res(res)