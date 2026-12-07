import sys
print("python", sys.version)
try:
    import material
    print("material", material.__version__)
except Exception as exc:
    print("material missing:", exc)
try:
    import awesome_pages_plugin
    print("awesome-pages ok")
except Exception as exc:
    print("awesome-pages missing:", exc)
try:
    import mkdocs
    print("mkdocs", mkdocs.__version__)
except Exception as exc:
    print("mkdocs missing:", exc)
