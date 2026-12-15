import sys
from src.logger import logging 
def error_msg_detail(error,error_detail:sys):
    _,_,tb_exc = error_detail.exc_info()
    file_name = tb_exc.tb_frame.f_code.co_filename
    error_msg = "Error occured at python script name [{0}] ,lineno [{1}] , error_message [{2}]".format(
        file_name,
        tb_exc.tb_lineno,
        str(error)
    )
    return error_msg
class CustomException(Exception):
    def __init__(self, error_message,error_det:sys):
        super().__init__(error_message)
        self.error_message = error_msg_detail(error_message,error_detail=error_det)
    def __str__(self):
        return self.error_message

