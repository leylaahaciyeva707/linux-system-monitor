from linux_monitor.metrics import read_cpu_times, memory_info


def test_read_cpu_times(tmp_path):
    path = tmp_path / "stat"
    path.write_text("cpu  10 2 3 40 5 0 0 0\ncpu0 1 1 1 1\n")
    assert read_cpu_times(str(path)) == (60, 45)


def test_memory_info(tmp_path):
    path = tmp_path / "meminfo"
    path.write_text("MemTotal: 1000 kB\nMemAvailable: 250 kB\nMemFree: 100 kB\n")
    result = memory_info(str(path))
    assert result["total_bytes"] == 1024000
    assert result["used_percent"] == 75.0
