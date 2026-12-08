from .node import Node
class Edge[T]:
    def __init__(self, source: Node[T], target: Node[T], weight: float = 1.0):
        self._source = source
        self._target = target
        self._weight = weight

    @property
    def target(self) -> Node[T]:
        return self._target


    @property
    def source(self) -> Node[T]:
        return self._source

    @property
    def weight(self) -> float:
        return self._weight
