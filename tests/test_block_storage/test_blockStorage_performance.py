import subprocess
import os
import shutil
import pytest
import datetime
import csv

# --- 1. 경로 관리 로직 (기존 로직 유지) ---
def get_project_root():
    current_path = os.path.abspath(__file__)
    while current_path != os.path.dirname(current_path):
        current_path = os.path.dirname(current_path)
        if 'data' in os.listdir(current_path):
            return current_path
    return os.path.dirname(os.path.abspath(__file__))

# --- 2. JMeter 실행 및 분석 픽스쳐 ---
@pytest.fixture
def jmeter_runner(auth_token):
    def _run(test_name, user_count, rampup, duration):
        root_dir = get_project_root()
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        run_id = f"{test_name}_u{user_count}_{timestamp}"
        
        # 경로 설정
        jmx_path = os.path.join(root_dir, "data", "blockstorage.jmx")
        base_report_dir = os.path.join(root_dir, "reports")
        if not os.path.exists(base_report_dir): os.makedirs(base_report_dir)
        
        result_jtl = os.path.join(base_report_dir, f"{run_id}.jtl")
        report_dir = os.path.join(base_report_dir, run_id)
        jmeter_bin = "C:\\qa\\apache-jmeter-5.6.3\\bin\\jmeter.bat"

        # 기존 리포트 및 결과 삭제
        if os.path.exists(result_jtl): os.remove(result_jtl)
        if os.path.isdir(report_dir): shutil.rmtree(report_dir)

        # JMeter CLI 명령어 (기존 구조 + 추가 변수 주입)
        command = [
            jmeter_bin, "-n",
            "-t", jmx_path,
            "-l", result_jtl,
            "-e", "-o", report_dir,
            f"-Jtoken={auth_token}",
            f"-Juser={user_count}",
            f"-Jrampup={rampup}",
            f"-Jduration={duration}",
            f"-Jloops=-1"  # 시간 기반 테스트를 위해 루프는 무한대 설정
        ]

        print(f"\n▶ [{test_name}] 실행: Users={user_count}, Ramp-up={rampup}s, Duration={duration}s")
        process = subprocess.run(command, capture_output=True, text=True)
        
        assert process.returncode == 0, f"JMeter 실행 실패: {process.stderr}"

        # CSV 분석 (에러율 및 응답시간 계산)
        total, errors, = 0, 0
        latencies = [] # 모든 응답 시간을 담을 리스트
        with open(result_jtl, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                total += 1
                latency = int(row['elapsed'])
                latencies.append(latency)
                if row['success'].lower() == 'false':
                    errors += 1
        
        if total > 0:
            latencies.sort()
            # 95% 위치의 인덱스 계산 (0-based index)
            p95_index = int(total * 0.95) - 1
            # 인덱스가 음수가 되지 않도록 방지
            p95_latency = latencies[max(0, p95_index)]
        else:
            p95_latency = 0
        error_rate = (errors / total) * 100 if total > 0 else 0
        
        return p95_latency, error_rate, report_dir

    return _run

# --- 3. 5가지 성능 테스트 시나리오 ---
'''
# 1. 부하 테스트 (Load Test): 평상시 기대 성능 확인 01/05 부터 사용금지중
def test_load_performance(jmeter_runner):
    p95, err, report = jmeter_runner("1_LOAD", user_count=50, rampup=10, duration=60)
    print(f"📊 [결과] P95: {p95:.2f}ms, 에러: {err:.2f}%, 리포트: {report}")
    assert err < 1.0, f"에러율 1% 미만 기준 위반: {err}%"
    assert p95 <= 2000, f"응답시간 2초 이내 기준 위반: {p95}ms"

# 2. 스트레스 테스트 (Stress Test): 점진적 증가로 임계점 확인
@pytest.mark.parametrize("users", [100, 200, 300])
def test_stress_performance(jmeter_runner, users):
    p95, err, _ = jmeter_runner(f"2_STRESS", user_count=users, rampup=20, duration=30)
    assert err < 1.0, f"사용자 {users}명 구간에서 에러율 기준 초과"
    assert p95 <= 2000

# 3. 내구성 테스트 (Soak Test): 장시간 가동 시 안정성 (예: 5분 실행)
def test_soak_performance(jmeter_runner):
    p95, err, _ = jmeter_runner("3_SOAK", user_count=30, rampup=10, duration=300)
    assert err < 1.0
    assert p95 <= 2000
'''
# 4. 스파이크 테스트 (Spike Test): 급격한 트래픽 유입 대응 (1초 램프업)
def test_spike_performance(jmeter_runner):
    p95, err, _ = jmeter_runner("4_SPIKE", user_count=400, rampup=1, duration=30)
    assert err < 1.0
    assert p95 <= 2000
'''
# 5. 용량 테스트 (Capacity Test): 목표 최대 동시 접속자 수 수용 여부
def test_capacity_performance(jmeter_runner):
    target_user = 500
    p95, err, _ = jmeter_runner("5_CAPACITY", user_count=target_user, rampup=60, duration=60)
    assert err < 1.0, f"목표 인원 {target_user}명 수용 불가"
    assert p95 <= 2000
'''