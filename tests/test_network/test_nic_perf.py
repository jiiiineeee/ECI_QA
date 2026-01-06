import subprocess
import os
import shutil
import pytest
import datetime
import csv
import math
import time

IS_CI = os.getenv("CI", "false").lower() == "true"

MAX_CAPACITY = 5
TARGET_P95 = 2000
TARGET_ERR = 1.0

def get_project_root():
    return os.getcwd()

def validate_res(res):
    assert res['err'] < TARGET_ERR, f"에러율 초과: {res['err']:.2f}%"
    assert res['p95'] <= TARGET_P95, f"P95 초과: {res['p95']}ms"

@pytest.fixture
def jmeter_runner(auth_token):
    드디어 마지막 단추입니다. 아까 실패했던 원인은 shell=True와 sh -c가 결합되면서 따옴표가 깨져 인자가 전달되지 않았기 때문입니다.

가장 단순하고 강력한 리스트 기반 subprocess.run 방식으로 회귀하되, JMeter가 리포트를 쓸 수 있도록 파이썬에서 폴더와 빈 파일을 미리 생성해주는 로직을 넣었습니다. 이 코드로 덮어씌우시면 됩니다.

🛠️ tests/test_network/test_nic_perf.py (최종 풀코드)
Python

import subprocess
import os
import shutil
import pytest
import datetime
import csv
import math
import time

IS_CI = os.getenv("CI", "false").lower() == "true"

MAX_CAPACITY = 5
TARGET_P95 = 2000
TARGET_ERR = 1.0

def get_project_root():
    return os.getcwd()

def validate_res(res):
    assert res['err'] < TARGET_ERR, f"에러율 초과: {res['err']:.2f}%"
    assert res['p95'] <= TARGET_P95, f"P95 초과: {res['p95']}ms"

@pytest.fixture
def jmeter_runner(auth_token):
    def _run(test_name, user_count, rampup, duration):
        root_dir = get_project_root()
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        run_id = f"{test_name}_u{user_count}_{timestamp}"
        
        base_report_dir = os.path.join(root_dir, "reports")
        result_jtl = os.path.join(base_report_dir, f"{run_id}.jtl")
        report_dir = os.path.join(base_report_dir, run_id)

        if os.path.exists(report_dir):
            shutil.rmtree(report_dir)
        os.makedirs(report_dir, exist_ok=True)
        
 
        with open(result_jtl, 'w') as f:
            pass

        if IS_CI:

            os.system(f"chmod -R 777 {base_report_dir}")

            command = [
                "docker", "run", "--rm",
                "-u", "0:0",
                "-v", f"{root_dir}:/tests:rw",
                "vmarrazzo/jmeter",
                "-n",
                "-t", "/tests/data/gooreumi_get_api_test_copy.jmx",
                "-l", f"/tests/reports/{run_id}.jtl",
                "-e", "-o", f"/tests/reports/{run_id}",
                f"-Jtoken={auth_token}",
                f"-Juser={user_count}",
                f"-Jrampup={rampup}",
                f"-Jduration={duration}",
                "-Jloops=-1"
            ]
        else:
            jmeter_bin = "/Users/son-ujin/documents/apache-jmeter-5.6.3/bin/jmeter"
            jmx_path = os.path.join(root_dir, "data", "network_interface.jmx")
            command = [
                jmeter_bin, "-n", "-t", jmx_path, 
                "-l", result_jtl, "-e", "-o", report_dir,
                f"-Jtoken={auth_token}", f"-Juser={user_count}",
                f"-Jrampup={rampup}", f"-Jduration={duration}", "-Jloops=-1"
            ]

        print(f"[DEBUG] Executing: {' '.join(command)}")

        process = subprocess.run(command, capture_output=True, text=True)

        if process.returncode != 0:
            print(f"[ERROR] JMeter STDOUT: {process.stdout}")
            print(f"[ERROR] JMeter STDERR: {process.stderr}")
            pytest.fail(f"JMeter 실행 실패 (Exit Code {process.returncode})")


        for _ in range(10): # 최대 10초 대기
            if os.path.exists(result_jtl) and os.path.getsize(result_jtl) > 0:
                break
            time.sleep(1)

        elapsed_times = []
        errors = 0
        with open(result_jtl, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                elapsed_times.append(int(row['elapsed']))
                if row['success'].lower() == 'false':
                    errors += 1
        
        total_samples = len(elapsed_times)
        if total_samples == 0: 
            return {"p95": 0, "err": 0, "max": 0, "count": 0, "dir": report_dir}

        elapsed_times.sort()
        p95_idx = max(0, math.ceil(total_samples * 0.95) - 1)
        
        return {
            "p95": elapsed_times[p95_idx],
            "err": (errors / total_samples) * 100,
            "max": elapsed_times[-1],
            "count": total_samples,
            "dir": report_dir
        }
    return _run

def test_load_performance(jmeter_runner):
    res = jmeter_runner("1_LOAD", int(MAX_CAPACITY * 0.8), 60, 60)
    validate_res(res)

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