class cycle:
    def __init__(self, iterable):
        self._items = list(iterable)
        if not self._items:
            raise ValueError("cycle() argument must not be empty")
        self._index = -1
    
    def __iter__(self):
        return self
    
    def __next__(self):
        self._index = (self._index + 1) % len(self._items)
        return self._items[self._index]
    
    def __prev__(self):
        self._index = (self._index - 1) % len(self._items)
        return self._items[self._index]


def previous(obj):
    """Global previous function that calls __prev__ method"""
    if hasattr(obj, '__prev__'):
        return obj.__prev__()
    else:
        raise TypeError(f"'{type(obj).__name__}' object is not reversible")
