from abc import abstractmethod
from .graph import Graph
from .node import Node

class UndirectedGraph[T](Graph[T]):
    @abstractmethod
    def get_neighbors(self, node: Node[T]) -> list[Node[T]]:
        neighbors: list[Node[T]] = []
        for edge in self._edges:
            if edge.source is node:
                neighbors.append(edge.target)
            elif edge.target is node:
                neighbors.append(edge.source)

        return neighbors