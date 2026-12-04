import importlib, pkgutil, os
def load():
    import newpages
    for m in sorted(pkgutil.iter_modules([os.path.dirname(__file__)]), key=lambda m: m.name):
        importlib.import_module("pages_new." + m.name)
    return newpages.PAGES
