import subprocess
import os
import shutil
import pytest

def get_project_root():
    current_path = os.path.abspath(__file__)
    while current_path != os.path.dirname(current_path):
        current_path = os.path.dirname(current_path)
        if 'data' in os.listdir(current_path):
            return current_path
    return os.path.dirname(os.path.abspath(__file__))

def test_elice_performance(auth_token, users=20, rampup=10, duration=20):
    root_dir = get_project_root()
    
    jmx_path = os.path.join(root_dir, "data", "gooreumi_get_api_test_copy.jmx")

    curr_dir = os.path.dirname(os.path.abspath(__file__))
    result_path = os.path.join(curr_dir, "result.jtl")
    report_path = os.path.join(curr_dir, "dashboard_report")

    jmeter_bin = r"C:\apache-jmeter-5.6.3\apache-jmeter-5.6.3\bin\jmeter.bat"

    if os.path.exists(result_path): os.remove(result_path)
    if os.path.isdir(report_path): shutil.rmtree(report_path)

    command = [
        jmeter_bin, "-n",
        "-t", jmx_path,
        "-l", result_path,
        "-e", "-o", report_path,
        f"-Jtoken={auth_token}",
        f"-Jusers={users}",      # 가상 유저 수
        f"-Jrampup={rampup}",    # 유저 투입 시간
        f"-Jduration={duration}" # 테스트 지속 시간
    ]

    print(f"\n🔥 실행 중: 유저 {users}명 / {duration}초 동안 테스트")

    process = subprocess.run(command, capture_output=True, text=True, cwd=curr_dir)

    if process.returncode != 0:
        print(f"❌ 에러 발생!\n{process.stderr}")
        print(f"🔍 표준 출력:\n{process.stdout}")
    
    assert process.returncode == 0, "JMeter 실행 실패"
    
    print("테스트 완료 및 리포트 생성 성공!")

    # --- 테스트 실행 예시 ---

    # 1. 스트레스 테스트 (500명까지 한계 측정)
    #test_elice_performance(auth_token, users=5, rampup=10, duration=20)

    # 2. 스파이크 테스트 (갑자기 300명 투입)
    #test_elice_performance(auth_token, users=300, rampup=1, duration=60)

    # 3. 내구성 테스트 (100명으로 1시간 버티기)
    #test_elice_performance(auth_token, users=100, rampup=10, duration=3600)
