import ifcopenshell
import ifcopenshell.util.placement as placement
from ifcpatch import execute, write

file_in = "MD_CE-S194-ARQ-X-000-MOD_BIM-R04.ifc"
model = ifcopenshell.open(file_in)


def extract_by_storey_name(name, out_path):
    q = f'IfcElement, location="{name}"'
    out = execute({"input": file_in, "file":model, "recipe": "ExtractElements", "arguments": [q]})
    write(out, out_path)


def list_levels():
    for s in model.by_type("IfcBuildingStorey"):
        z = placement.get_storey_elevation(s)  # passa o STOREY, não o model
        level_name = s.Name
        file_name = f"MD_CE-S194-ARQ-X-000-{level_name}.ifc"
        
        print(s.Name, z)
        extract_by_storey_name(level_name, file_name)


def main():
    #teste1: extract_by_storey_name("SUBSOLO", "MD_CE-S194-ARQ-X-000-SUBSOLO-R04.ifc")
    list_levels()
    

main()