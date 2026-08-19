import sys
from networksecurity.logging import logger

class NetworkSecurityException(Exception):
    def __init__(self, error_message, error_details:sys):
        self.error_message = error_message
        _,_,exc_tb = error_details.exc_info()

    def __str__(self):
        return "Error occured in python name [{0}] line number [{1}] error message [{2}]"

if __name__=='__main__':
    try:
        logger.logging.info("ENTER THE TRY BLOCK")
        a=1/0
        print("this will not be printed", a)
    except Exception as e:
        raise NetworkSecurityException(e, sys)

# import sys


# class NetworkSecurityException(Exception):

#     def __init__(self, error_message, error_details: sys):
#         super().__init__(error_message)

#         _, _, exc_tb = error_details.exc_info()

#         self.line_number = exc_tb.tb_lineno
#         self.file_name = exc_tb.tb_frame.f_code.co_filename
#         self.error_message = str(error_message)

#     def __str__(self):
#         return (
#             f"Error occurred in python file "
#             f"[{self.file_name}] "
#             f"line number [{self.line_number}] "
#             f"error message [{self.error_message}]"
#         )