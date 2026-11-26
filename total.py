def total(monto):
    if monto < 0:
        raise ValueError("Monto negativo")
    if monto > 100:
        return monto
    return monto
