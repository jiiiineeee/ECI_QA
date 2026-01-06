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
        container_name = f"jmeter_run_{timestamp}" # 고유 컨테이너 이름
        
        base_report_dir = os.path.join(root_dir, "reports")
        result_jtl = os.path.join(base_report_dir, f"{run_id}.jtl")
        report_dir = os.path.join(base_report_dir, run_id)

        # 호스트 reports 폴더 준비
        os.makedirs(base_report_dir, exist_ok=True)

        if IS_CI:
            # 1. 도커 내부 경로 (호스트와 마운트하지 않은 독립 공간)
            container_jtl = f"/tmp/{run_id}.jtl"
            container_report = f"/tmp/{run_id}"

            # 2. 도커 실행 (JMX 파일만 읽기 전용으로 마운트)
            command = [
                "docker", "run", "--name", container_name,
                "-v", f"{root_dir}/data:/tests/data:ro",
                "vmarrazzo/jmeter",
                "-n", "-t", "/tests/data/gooreumi_get_api_test_copy.jmx",
                "-l", container_jtl,
                "-e", "-o", container_report,
                f"-Jtoken={auth_token}", f"-Juser={user_count}",
                f"-Jrampup={rampup}", f"-Jduration={duration}", "-Jloops=-1"
            ]
            
            print(f"[DEBUG] JMeter 실행 중... (Container: {container_name})")
            process = subprocess.run(command, capture_output=True, text=True)

            if process.returncode != 0:
                print(f"[ERROR] JMeter STDOUT: {process.stdout}")
                print(f"[ERROR] JMeter STDERR: {process.stderr}")
                subprocess.run(["docker", "rm", "-f", container_name])
                pytest.fail(f"JMeter 실행 실패 (Exit Code {process.returncode})")

            # 3. [근본 해결] 결과물을 호스트로 복사 (cp 명령어 사용)
            print(f"[DEBUG] 결과물 추출 중...")
            subprocess.run(["docker", "cp", f"{container_name}:{container_jtl}", result_jtl])
            subprocess.run(["docker", "cp", f"{container_name}:{container_report}", report_dir])
            
            # 4. 컨테이너 삭제
            subprocess.run(["docker", "rm", "-f", container_name])
        else:
            # 로컬 실행 로직
            jmeter_bin = "/Users/son-ujin/documents/apache-jmeter-5.6.3/bin/jmeter"
            jmx_path = os.path.join(root_dir, "data", "network_interface.jmx")
            if os.path.exists(report_dir): shutil.rmtree(report_dir)
            os.makedirs(report_dir, exist_ok=True)
            
            command = [
                jmeter_bin, "-n", "-t", jmx_path, 
                "-l", result_jtl, "-e", "-o", report_dir,
                f"-Jtoken={auth_token}", f"-Juser={user_count}",
                f"-Jrampup={rampup}", f"-Jduration={duration}", "-Jloops=-1"
            ]
            process = subprocess.run(command, capture_output=True, text=True)

        # 결과 JTL 파싱
        elapsed_times = []
        errors = 0
        
        # 파일이 복사될 때까지 아주 잠깐 대기
        for _ in range(5):
            if os.path.exists(result_jtl): break
            time.sleep(1)

        if not os.path.exists(result_jtl):
            pytest.fail(f"결과 JTL 파일을 찾을 수 없습니다: {result_jtl}")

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