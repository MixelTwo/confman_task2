from package import Package


def create_uml_for_package(package: Package) -> str:
    lines = [
        "@startuml",
        "skinparam dpi 150",
        "left to right direction",
        "hide empty description"
    ]

    seen = set()
    edges = set()

    def format_name(pkg: Package) -> str:
        return f'N{pkg.group_id}_{pkg.artifact_id}_{pkg.version}'.replace('-', '_').replace('.', '_') \
            .replace('$', '').replace('{', '').replace('}', '')

    def add_edges(pkg: Package):
        key = pkg._key()
        if key in seen:
            return
        seen.add(key)

        key = key.replace('$', '').replace('{', '').replace('}', '')
        lines.append(f'object "{key}" as {format_name(pkg)}{" #88888888" if pkg.filtered else ""}')

        for dep in pkg.dependencies:
            edges.add((format_name(pkg), format_name(dep)))
            add_edges(dep)

    add_edges(package)

    for src, dst in edges:
        lines.append(f"{src} --> {dst}")

    lines.append("@enduml")
    return "\n".join(lines)
