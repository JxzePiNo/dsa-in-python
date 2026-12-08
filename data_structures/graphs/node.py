class Node[T]:
    def __init__(self, value: T):
        self._value = value

    def get_value(self) -> T:
        return self._value