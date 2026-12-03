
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

    

    # Afficher le résultat sous forme JSON
    print(json.dumps(
        result.model_dump(mode="json"),
        indent=4
    ))

    # Vérifications
    assert result.success is True
    assert result.function == "get_cpu_usage"
    assert result.data is not None

    print("\n✅ CPU collector fonctionne correctement !")

    print("\n========== CPU PAR CŒUR ==========")


    result2 = get_cpu_per_core()  # Exécution du collector

    print(json.dumps(
        result2.model_dump(mode="json"),
        indent=4
    ))

    assert result2.success is True
    assert result2.function == "get_cpu_per_core"
    assert result2.data is not None

    print("✅ CPU par cœur fonctionne correctement !")

     # TEST 1 : Espace disque
    result = get_disk_usage()

    print("\n========== DISK USAGE ==========")
    print(json.dumps(result.model_dump(mode="json"), indent=4))

    assert result.success is True
    assert result.function == "get_disk_usage"
    assert result.data is not None

    print("CPU-independent: Disk usage fonctionne !")


    # TEST 2 : Activité disque
    result2 = get_disk_io()

    print("\n========== DISK IO ==========")
    print(json.dumps(result2.model_dump(mode="json"), indent=4))

    assert result2.success is True
    assert result2.function == "get_disk_io"
    assert result2.data is not None

    print("Disk IO fonctionne !")


    # TEST 3 : Partitions
    result3 = get_disk_partitions()

    print("\n========== DISK PARTITIONS ==========")
    print(json.dumps(result3.model_dump(mode="json"), indent=4))

    assert result3.success is True
    assert result3.function == "get_disk_partitions"
    assert result3.data is not None

    print("Disk partitions fonctionne !")


if __name__ == "__main__":
    main()
