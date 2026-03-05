from loguru import logger

logger.add("trading.log", rotation="1 MB")