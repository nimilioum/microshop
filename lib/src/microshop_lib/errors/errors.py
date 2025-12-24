class DomainError(Exception):
    pass

class ObjectChangedError(DomainError):
    pass

class ObjectNotFoundError(DomainError):
    pass
