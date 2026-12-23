#user defined exception haha
class CustomException(Exception):
    
    def __init__(self, error: Exception):
        #keeps the the track where the error has occured and which sequence of funcs led it
        tb = error.__traceback__
        while tb and tb.tb_next:
            tb = tb.tb_next

        if tb:
            file = tb.tb_frame.f_code.co_filename
            message = f"{type(error).__name__} in {file}, line {tb.tb_lineno}: {error}"
        else:
            message = f"{type(error).__name__}: {error}"

        super().__init__(message)

#this is test code only runs if we run exception.py for other it would give custom error
if __name__ == "__main__":
    from src.logger import logger

    try:
        1 / 0
    except Exception as e:
        logger.error(CustomException(e))