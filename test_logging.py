import logging
def test_logging_writes(tmp_path):
    logfile = tmp_path / "test.log"
    handler = logging.FileHandler(str(logfile))
    logger = logging.getLogger("testlogger")
    logger.setLevel(logging.INFO)
    logger.addHandler(handler)
    logger.info("hello")
    handler.close()
    assert logfile.exists()
    content = open(logfile).read()
    assert "hello" in content
