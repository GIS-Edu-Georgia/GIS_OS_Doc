def classFactory(iface):
    from .plugin import ScriptDoctor
    return ScriptDoctor(iface)
