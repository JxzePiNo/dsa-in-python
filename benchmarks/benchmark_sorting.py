import inspect
import random
import time
import algorithms.sorting as sorting_module
from algorithms.sorting import Sorter
from algorithms.sorting.base import Comparable


def measure_time[T: Comparable](sorter: Sorter, data: list[T]) -> float:
    dataset = data.copy()
    start = time.perf_counter()
    sorter.sort(dataset)
    end = time.perf_counter()
    return (end - start) * 1000


def get_all_sorters() -> list[Sorter]:
    sorters: list[Sorter] = []
    for _, obj in inspect.getmembers(sorting_module, inspect.isclass):
        if issubclass(obj, Sorter) and not inspect.isabstract(obj):
            sorters.append(obj())
    return sorters


def generate_datasets(size: int, seed: int = 42) -> dict[str, list[int]]:
    # Il seed fisso garantisce che gli array siano identici ad ogni singolo run
    rng = random.Random(seed)
    base_random = [rng.randint(0, 10_000) for _ in range(size)]

    return {
        "Random": base_random,
        "Already Sorted": sorted(base_random),
        "Reversed": sorted(base_random, reverse=True),
        "Many Duplicates": [rng.randint(0, 10) for _ in range(size)],
    }


def run_all_benchmarks(size: int = 2_000) -> None:
    sorters = get_all_sorters()
    datasets = generate_datasets(size)

    for scenario_name, data in datasets.items():
        print(f"\n=== BENCHMARK: {scenario_name} ({size} elementi) ===")
        for sorter in sorters:
            elapsed_ms = measure_time(sorter, data)
            print(f"{sorter.__class__.__name__:<18}: {elapsed_ms:.4f} ms")


if __name__ == "__main__":
    run_all_benchmarks()