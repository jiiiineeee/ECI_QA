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

        local_jmx_path = os.path.join(root_dir, "data", "network_interface.jmx")

        if os.path.exists(report_dir):
            shutil.rmtree(report_dir)
        os.makedirs(report_dir, exist_ok=True) 

        if IS_CI:
            os.system(f"chmod -R 777 {base_report_dir}")
            
            container_cmd = (
                f"mkdir -p /tmp/results && "
                f"jmeter -n -t /tests/data/gooreumi_get_api_test_copy.jmx "
                f"-l /tests/reports/{run_id}.jtl "
                f"-e -o /tmp/results "
                f"-Jtoken={auth_token} -Juser={user_count} "
                f"-Jrampup={rampup} -Jduration={duration} -Jloops=-1 && "
                f"cp -r /tmp/results/* /tests/reports/{run_id}/"
            )

            full_command = [
                "docker", "run", "--rm",
                "-u", "0:0",
                "-v", f"{root_dir}:/tests:rw",
                "vmarrazzo/jmeter",
                "sh", "-c", f"\"{container_cmd}\""
            ]
            process = subprocess.run(" ".join(full_command), shell=True, capture_output=True, text=True)
        else:
            command = [
                "/Users/son-ujin/documents/apache-jmeter-5.6.3/bin/jmeter", "-n", 
                "-t", local_jmx_path, 
                "-l", result_jtl, 
                "-e", "-o", report_dir,
                f"-Jtoken={auth_token}", f"-Juser={user_count}",
                f"-Jrampup={rampup}", f"-Jduration={duration}", f"-Jloops=-1"
            ]
            process = subprocess.run(command, capture_output=True, text=True)

        if process.returncode != 0:
            print(f"[ERROR] JMeter STDOUT: {process.stdout}")
            print(f"[ERROR] JMeter STDERR: {process.stderr}")
            assert process.returncode == 0, f"JMeter 실행 실패 (Exit Code {process.returncode})"

        
        time.sleep(2) 

        if not os.path.exists(result_jtl):
            pytest.fail(f"결과 JTL 파일을 찾을 수 없습니다: {result_jtl}")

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