def total(monto):
    if monto < 0:
        raise ValueError("Monto negativo")
    if monto >= 100:
        return monto - 10
    return monto
