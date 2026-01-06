# import subprocess
# import os
# import shutil
# import pytest
# import datetime
# import csv
# import math

# def get_project_root():
#     current_path = os.path.abspath(__file__)
#     while current_path != os.path.dirname(current_path):
#         current_path = os.path.dirname(current_path)
#         if 'data' in os.listdir(current_path):
#             return current_path
#     return os.path.dirname(os.path.abspath(__file__))

# def test_elice_performance(auth_token):
#     root_dir = get_project_root()
    
#     jmx_path = os.path.join(root_dir, "data", "gooreumi_get_api_test_copy.jmx")

#     curr_dir = os.path.dirname(os.path.abspath(__file__))
#     result_path = os.path.join(curr_dir, "result.jtl")
#     report_path = os.path.join(curr_dir, "dashboard_report")

#     jmeter_bin = "C:/Users/user/Documents/apache-jmeter-5.6.3/bin/jmeter.bat"

#     if os.path.exists(result_path): os.remove(result_path)
#     if os.path.isdir(report_path): shutil.rmtree(report_path)

#     command = [
#         jmeter_bin, "-n",
#         "-t", jmx_path,
#         "-l", result_path,
#         "-e", "-o", report_path,
#         f"-Jtoken={auth_token}"
#     ]

#     print(f"\n🚀 프로젝트 루트: {root_dir}")
#     print(f"📂 JMX 절대 경로: {jmx_path}")

#     process = subprocess.run(command, capture_output=True, text=True, cwd=curr_dir)

#     if process.returncode != 0:
#         print(f"❌ 에러 발생!\n{process.stderr}")
#         print(f"🔍 표준 출력:\n{process.stdout}")
    
#     assert process.returncode == 0, "JMeter 실행 실패"
    
#     print("테스트 완료 및 리포트 생성 성공!")

# #==================================
# # from datetime import datetime

# # def test_run_integrated_spike(auth_token):
# #     root_dir = get_project_root()
# #     jmx_path = os.path.join(root_dir, "data", "gooreumi_get_api_test_copy.jmx")
# #     curr_dir = os.path.dirname(os.path.abspath(__file__))
# #     jmeter_bin = "C:/Users/user/Documents/apache-jmeter-5.6.3/bin/jmeter.bat"

# #     #하나의 결과 파일로 합치기 위해 경로 고정
# #     timestamp = datetime.now().strftime("%H%M%S")
# #     result_path = os.path.join(curr_dir, f"integrated_spikeresult{timestamp}.jtl")
# #     report_path = os.path.join(curr_dir, f"integratedreport{timestamp}")

# #     #시나리오 정의: (유저수, 램프업, 지속시간, 단계명)
# #     steps = [
# #         (50, 10, 120, "1_Normal"),  # 평상시 부하
# #         (190, 1, 60, "2_Spike"),    # 1초 만에 350명 폭주 (스파이크)
# #         (50, 5, 120, "3_Recovery")  # 다시 50명으로 감소 (회복력 측정)
# #     ]

# #     print(f"🔥 통합 시나리오 테스트 시작 (결과: {os.path.basename(result_path)})")

# #     for users, rampup, duration, name in steps:
# #         print(f"📍 현재 단계: {name} (Users: {users}, Ramp-up: {rampup}s)")

# #         #-n (Non-GUI), -t (JMX 경로), -l (결과 파일 경로)
# #         #주의: -l 경로가 같으면 JMeter가 데이터를 기존 파일 뒤에 이어서 씁니다(Append).
# #         command = [
# #             jmeter_bin, "-n",
# #             "-t", jmx_path,
# #             "-l", result_path, 
# #             f"-Jtoken={auth_token}",
# #             f"-Jusers={users}",
# #             f"-Jrampup={rampup}",
# #             f"-Jduration={duration}"
# #         ]

# #        #각 단계 실행 (보고서 생성 옵션 -e -o는 마지막에 한 번만 수행)
# #         subprocess.run(command, capture_output=True, text=True, cwd=curr_dir)

# #     #모든 단계가 끝난 후, 쌓인 .jtl 파일을 바탕으로 통합 리포트(HTML) 생성
# #     print("📊 모든 단계 완료. 통합 리포트 생성 중...")
# #     gen_report_cmd = [
# #         jmeter_bin, "-g", result_path, "-o", report_path
# #     ]
# #     subprocess.run(gen_report_cmd, capture_output=True, text=True, cwd=curr_dir)

# #     print(f"✅ 통합 리포트 생성 성공: {report_path}") 





# #-------------------------


# # # --- 1. 경로 관리 로직 (기존 로직 유지) ---
# # def get_project_root():
# #     current_path = os.path.abspath(__file__)
# #     while current_path != os.path.dirname(current_path):
# #         current_path = os.path.dirname(current_path)
# #         if 'data' in os.listdir(current_path):
# #             return current_path
# #     return os.path.dirname(os.path.abspath(__file__))

# # # --- 2. JMeter 실행 및 분석 픽스쳐 ---
# # @pytest.fixture
# # def jmeter_runner(auth_token):
# #     def _run(test_name, user_count, rampup, duration):
# #         root_dir = get_project_root()
# #         timestamp = datetime.datetime.now().strftime("%Y%m%d")
# #         run_id = f"{test_name}_u{user_count}_{timestamp}"
        
# #         # 경로 설정
# #         jmx_path = os.path.join(root_dir, "data", "gooreumi_get_api_test_copy.jmx")
# #         base_report_dir = os.path.join(root_dir, "reports")
# #         if not os.path.exists(base_report_dir): os.makedirs(base_report_dir)
        
# #         result_jtl = os.path.join(base_report_dir, f"{run_id}.jtl")
# #         report_dir = os.path.join(base_report_dir, run_id)
# #         jmeter_bin = "C:/Users/user/Documents/apache-jmeter-5.6.3/bin/jmeter.bat"

# #         # 기존 리포트 및 결과 삭제
# #         if os.path.exists(result_jtl): os.remove(result_jtl)
# #         if os.path.isdir(report_dir): shutil.rmtree(report_dir)

# #         # JMeter CLI 명령어 (기존 구조 + 추가 변수 주입)
# #         command = [
# #             jmeter_bin, "-n",
# #             "-t", jmx_path,
# #             "-l", result_jtl,
# #             "-e", "-o", report_dir,
# #             f"-Jtoken={auth_token}",
# #             f"-Juser={user_count}",
# #             f"-Jrampup={rampup}",
# #             f"-Jduration={duration}",
# #             f"-Jloops=-1"  # 시간 기반 테스트를 위해 루프는 무한대 설정
# #         ]

# #         print(f"\n▶ [{test_name}] 실행: Users={user_count}, Ramp-up={rampup}s, Duration={duration}s")
# #         process = subprocess.run(command, capture_output=True, text=True)
        
# #         assert process.returncode == 0, f"JMeter 실행 실패: {process.stderr}"
# #         # CSV 분석 (P95 및 에러율 계산)
# #         total, errors = 0, 0
# #         latencies = []  # 모든 응답 시간을 담을 리스트

# #         with open(result_jtl, mode='r', encoding='utf-8') as f:
# #             reader = csv.DictReader(f)
# #             for row in reader:
# #                 total += 1
# #                 latency = int(row['elapsed'])
# #                 latencies.append(latency)  # 전체 레이턴시 저장
                
# #                 if row['success'].lower() == 'false':
# #                     errors += 1

# #         # 데이터 분석
# #         if total > 0:
# #             latencies.sort()  # 오름차순 정렬
# #             # P95 인덱스 계산 (데이터의 95% 지점)
# #             p95_index = math.ceil(total * 0.95) - 1
# #             p95_latency = latencies[p95_index]
            
# #             error_rate = (errors / total) * 100
# #         else:
# #             p95_latency, error_rate = 0, 0

# #         return p95_latency, error_rate, report_dir  # 이제 평균 대신 p95를 반환
# #     return _run

# # # # --- 3. 5가지 성능 테스트 시나리오 ---

# # # 1. 부하 테스트 (Load Test): 평상시 기대 성능 확인
# # def test_load_performance(jmeter_runner):
# #     p95, err, report = jmeter_runner("1_LOAD", user_count=50, rampup=10, duration=300)
# #     print(f"📊 [결과] P95 레이턴시: {p95}ms, 에러: {err:.2f}%, 리포트: {report}")
# #     assert err < 1.0, f"에러율 기준 위반: {err}%"
# #     # 평균 2초가 아니라, 상위 95%의 유저가 2초 이내에 응답받았는지 확인
# #     assert p95 <= 2000, f"P95 응답시간 기준(2s) 위반: {p95}ms"

# # # # 2. 스트레스 테스트 (Stress Test): 점진적 증가로 임계점 확인
# # # @pytest.mark.parametrize("users", [100, 200, 300])
# # # def test_stress_performance(jmeter_runner, users):
# # #     p95, err, _ = jmeter_runner(f"2_STRESS", user_count=users, rampup=20, duration=180)
# # #     assert err < 1.0, f"사용자 {users}명 구간에서 에러율 기준 초과"
# # #     assert p95 <= 2000

# # # # 3. 내구성 테스트 (Soak Test): 장시간 가동 시 안정성 (예: 5분 실행)
# # # def test_soak_performance(jmeter_runner):
# # #     p95, err, _ = jmeter_runner("3_SOAK", user_count=100, rampup=10, duration=300)
# # #     assert err < 1.0
# # #     assert p95 <= 2000

# # # # 4. 스파이크 테스트 (Spike Test): 급격한 트래픽 유입 대응 (1초 램프업)
# # # def test_spike_performance(jmeter_runner):
# # #     p95, err, _ = jmeter_runner("4_SPIKE", user_count=400, rampup=1, duration=30)
# # #     assert err < 1.0
# # #     assert p95 <= 2000

# # # # 5. 용량 테스트 (Capacity Test): 목표 최대 동시 접속자 수 수용 여부
# # # def test_capacity_performance(jmeter_runner):
# # #     target_user = 500
# # #     p95, err, _ = jmeter_runner("5_CAPACITY", user_count=target_user, rampup=60, duration=60)
# # #     assert err < 1.0, f"목표 인원 {target_user}명 수용 불가"
# # #     assert p95 <= 2000