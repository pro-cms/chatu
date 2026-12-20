"""Sifa ambazo Chatu inaziongeza kwenye vitu vya Django."""


def imetumwa(ombi):
    """`ombi.imetumwa`: Kweli kama mtumiaji ametuma fomu."""
    return ombi.method == "POST"
