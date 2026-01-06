import logging
import os
from datetime import datetime



# =================================================================
# !!!!   로거 사용법    !!!!
# =================================================================
#
# 프로젝트 규모를 고려하여 Info, Debug 두 가지의 로그만을 사용합니다.
# 
# Log.i(" 로그 정보 입력 ")  ex:테스트 진행상황, 테스트 정보
# Log.d(f"Response_status:{Response.status_code}") ex.디버깅할 때 참고할 정보
#
# =================================================================


class Log:
    _logger = None

    @classmethod
    def setup(cls, module_name, root_dir):
        cls._logger = logging.getLogger(module_name)
        cls._logger.setLevel(logging.DEBUG)
        
        if cls._logger.hasHandlers():
            cls._logger.handlers.clear()

        # 경로 설정
        clean_name = module_name.replace("test_", "")
        log_dir = os.path.join(root_dir, "reports", "logs", clean_name)
        
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)

        # 파일 핸들러 
        file_path = os.path.join(log_dir, f"{datetime.now().strftime('%Y-%m-%d')}.log")
        file_handler = logging.FileHandler(file_path, encoding='utf-8')
        file_handler.setFormatter(logging.Formatter('%(asctime)s [%(levelname)s] %(message)s'))
        file_handler.setLevel(logging.DEBUG)  
        
        # 콘솔 핸들러
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(logging.Formatter(f'[{clean_name.upper()}] %(message)s'))
        console_handler.setLevel(logging.INFO)  

        cls._logger.addHandler(file_handler)
        cls._logger.addHandler(console_handler)

    @classmethod
    def i(cls, msg):
        if cls._logger: cls._logger.info(msg)

    @classmethod
    def d(cls, msg):
        if cls._logger: cls._logger.debug(msg)

