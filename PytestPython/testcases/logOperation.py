import logging


class LogOperation:
    @staticmethod
    def logger():
        logging.basicConfig(
            filename="..\\logs\\logfile.log",
            format=' %(name)s :: %(levelname)-8s :: %(message)s',
            level=logging.INFO,
            datefmt='%m%d/%Y %I:%M:%S %p'
        )
        log = logging.getLogger("TestLogger")
        return log

#logger = logger()
#logger.info("test info logger")
#logger.error("test error logger")

