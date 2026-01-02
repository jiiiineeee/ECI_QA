import subprocess
import os
import shutil
import pytest
import datetime

def get_project_root():
    current_path = os.path.abspath(__file__)
    while current_path != os.path.dirname(current_path):
        current_path = os.path.dirname(current_path)
        if 'data' in os.listdir(current_path):
            return current_path
    return os.path.dirname(os.path.abspath(__file__))

def test_elice_performance(auth_token, user_count=300):
    root_dir = get_project_root()
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    run_id = f"report_u{user_count}_{timestamp}"
    jmx_path = os.path.join(root_dir, "data", "gooreumi_get_api_test_copy.jmx")
    curr_dir = os.path.dirname(os.path.abspath(__file__))
    base_report_dir = os.path.join(root_dir, "reports")
    if not os.path.exists(base_report_dir): os.makedirs(base_report_dir)
    
    result_path = os.path.join(base_report_dir, f"{run_id}.jtl")
    report_path = os.path.join(base_report_dir, run_id) # 폴더로 생성됨


    jmeter_bin = "/Users/son-ujin/documents/apache-jmeter-5.6.3/bin/jmeter"

    if os.path.exists(result_path): os.remove(result_path)
    if os.path.isdir(report_path): shutil.rmtree(report_path)

    command = [
        jmeter_bin, "-n",
        "-t", jmx_path,
        "-l", result_path,
        "-e", "-o", report_path,
        f"-Jtoken={auth_token}",
        f"-Juser={user_count}"
    ]

    print(f"\n🚀 프로젝트 루트: {root_dir}")
    print(f"📂 JMX 절대 경로: {jmx_path}")

    process = subprocess.run(command, capture_output=True, text=True, cwd=curr_dir)

    if process.returncode != 0:
        print(f"❌ 에러 발생!\n{process.stderr}")
        print(f"🔍 표준 출력:\n{process.stdout}")
    
    assert process.returncode == 0, "JMeter 실행 실패"
    
    print("테스트 완료 및 리포트 생성 성공!")