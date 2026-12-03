
import json

from collectors.cpu import get_cpu_usage


from collectors.cpu import get_cpu_per_core

from collectors.disk import (
    get_disk_usage,
    get_disk_io,
    get_disk_partitions
)



def main():
    result = get_cpu_usage()

    print(json.dumps(result, indent=4))

    assert 0 <= result["cpu_usage_percent"] <= 100
    assert result["physical_cores"] is None or result["physical_cores"] > 0
    assert result["logical_processors"] is None or result["logical_processors"] > 0

    print("\n✅ CPU collector fonctionne correctement !")

    print("\n========== CPU PAR CŒUR ==========")


    result2 = get_cpu_per_core()

    print(json.dumps(result2, indent=4))
    assert result2["cores_usage_percent"]

    print("✅ CPU par cœur fonctionne correctement !")

     # TEST 1 : Espace disque
    result = get_disk_usage()

    print("\n========== DISK USAGE ==========")
    print(json.dumps(result, indent=4))

    assert "partitions" in result

    print("CPU-independent: Disk usage fonctionne !")


    # TEST 2 : Activité disque
    result2 = get_disk_io()

    print("\n========== DISK IO ==========")
    print(json.dumps(result2, indent=4))

    assert "disks" in result2

    print("Disk IO fonctionne !")


    # TEST 3 : Partitions
    result3 = get_disk_partitions()

    print("\n========== DISK PARTITIONS ==========")
    print(json.dumps(result3, indent=4))

    assert "partitions" in result3

    print("Disk partitions fonctionne !")


if __name__ == "__main__":
    main()
