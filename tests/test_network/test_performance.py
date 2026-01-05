import subprocess
import os
import shutil
import pytest
import requests
from config.config import Config


def get_project_root():
    current_path = os.path.abspath(__file__)
    while current_path != os.path.dirname(current_path):
        current_path = os.path.dirname(current_path)
        if 'data' in os.listdir(current_path):
            return current_path
    return os.path.dirname(os.path.abspath(__file__))

def create_public_ip(auth_token):
    url = f"{Config.API_URL}/network/public_ip"
    headers = {
        "Authorization": f"Bearer {auth_token}",
        "Content-Type": "application/json",
    }
    payload = {
        "zone_id": Config.ZONE_ID,
        "dr": False,
        "ddos": True,
        "tags": {}
    }

    res = requests.post(url, headers=headers, json=payload)
    res.raise_for_status()
    return res.json()["id"]

def test_elice_performance(auth_token):
    root_dir = get_project_root()
    
    public_ip_id = create_public_ip(auth_token)
    print(f"🌐 생성된 public_ip_id: {public_ip_id}")

    # jmx_path = os.path.join(root_dir, "data", "ggooreumi_get_api_test_copy.jmx")

    jmx_files = [
        "net_fr_01_patch.jmx",
        "net_fr_02_get.jmx",
        "net_fr_03_modify.jmx",
        "net_fr_04_delete.jmx",
        "net_fr_05_reorder.jmx",
        "net_ip_02_get.jmx",
        "net_ip_03_patch.jmx",
        "net_ip_04_delete.jmx",
    ]

    curr_dir = os.path.dirname(os.path.abspath(__file__))
    jmeter_bin = r"C:\tools\apache-jmeter-5.6.3\bin\jmeter.bat"

    for jmx in jmx_files:
        jmx_path = os.path.join(root_dir, "data", jmx)

        name = os.path.splitext(jmx)[0]

        result_path = os.path.join(curr_dir, f"{name}.jtl")
        report_path = os.path.join(curr_dir, f"{name}_report")

        if os.path.exists(result_path):
            os.remove(result_path)
        if os.path.isdir(report_path):
            shutil.rmtree(report_path)

        command = [
            jmeter_bin, "-n",
            "-t", jmx_path,
            "-l", result_path,
            "-e", "-o", report_path,
            f"-Jtoken={auth_token}",
            f"-Jvnet_id={Config.VNET_ID}",
            f"-Jpublic_ip_id={public_ip_id}",
        ]

        print(f"\n🚀 프로젝트 루트: {root_dir}")
        print(f"▶️ 실행 중: {jmx}")
        print(f"📂 JMX 절대 경로: {jmx_path}")

        process = subprocess.run(command, capture_output=True, text=True, cwd=curr_dir)

        if process.returncode != 0:
            print(f"❌ 에러 발생!\n{process.stderr}")
            print(f"🔍 표준 출력:\n{process.stdout}")
        
        assert process.returncode == 0, "JMeter 실행 실패"
    
    print("\n✅ 모든 JMX 테스트 완료 및 리포트 생성 성공!")
