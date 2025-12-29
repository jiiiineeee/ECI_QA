import logging

def setup_logger(name: str):
    logger = logging.getLogger(name)

    if logger.handlers:
        return logger  # 중복 생성 방지

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] %(name)s - %(message)s"
    )

    handler = logging.StreamHandler()
    handler.setFormatter(formatter)

    logger.addHandler(handler)
    logger.propagate = False

    return logger
