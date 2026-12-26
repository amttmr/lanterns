from graphlib import TopologicalSorter
deps = {"score": {"train"}, "train": {"split"}, "split": {"check"}}
print(" -> ".join(TopologicalSorter(deps).static_order()))
