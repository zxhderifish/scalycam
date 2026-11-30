"""ScalyCam P0 scale base. Dimensions in millimeters.

Run with CadQuery and trimesh; --reference accepts the Stowed.step assembly
inside the R12 CAD package. Only the base is new to this scale assembly.
"""
import argparse
import json
from pathlib import Path

import cadquery as cq
import trimesh

HERE = Path(__file__).resolve().parent
FIXED_SLOTS = ((70, 72), (85, 87))
MOVING_SLOTS = ((123, 125), (138, 140))


def box(x, y, z, width, depth, height):
    return cq.Solid.makeBox(width, depth, height, cq.Vector(x, y, z))


def cylinder(x, y, z, diameter, height):
    return cq.Solid.makeCylinder(diameter / 2, height, cq.Vector(x, y, z))


def slot(x1, x2, z0, z1, diameter):
    return (cq.Workplane("XY", origin=((x1+x2)/2, 73, z0))
            .slot2D(x2-x1+diameter, diameter).extrude(z1-z0).val())


def build_base():
    # A continuous underside bears directly on a level table. The only two
    # penetrations are the fasteners for the fixed load-cell end.
    floor = (cq.Workplane("XY", origin=(105, 56, 0)).box(188, 172, 3.2, centered=(True,True,False))
             .edges("|Z").fillet(9).val())
    seat = box(64, 62.5, 2.9, 29, 21, 7.1)
    result = floor.fuse(seat)
    for lo, hi in FIXED_SLOTS:
        result = result.cut(slot(lo,hi,-1,11,5.7), slot(lo,hi,-1,6.7,11))
    result = result.clean()
    assert result.isValid() and len(result.Solids()) == 1
    return result


def zero_overlap(a,b):
    overlap = a.intersect(b).Volume()
    assert overlap < .001, overlap


def run(reference):
    base = build_base()
    dest = HERE / "stl" / "P0_base.stl"
    dest.parent.mkdir(exist_ok=True)
    cq.exporters.export(base.translate((-11,30,0)), str(dest), tolerance=.035, angularTolerance=.12)
    mesh = trimesh.load_mesh(dest)
    assert mesh.is_volume and len(mesh.split()) == 1 and min(mesh.bounds[0]) > -.001

    old = cq.Assembly.load(str(reference))
    def original(name):
        node = old.objects[name]
        return node.obj.located(node.loc * node.obj.location())

    deck = original("Floating_scale_deck")
    spider = original("Hidden_load_spider")
    # Representative occupied space for the user's insulated HX711 board and
    # pin headers, including adhesive. Its lead exits the open right side.
    amp_clearance = box(147,102.5,3.2,40,25,13)
    moving = cq.Compound.makeCompound([deck,spider])
    check_move = moving.translate((0,0,-.5))
    zero_overlap(base,check_move)
    zero_overlap(amp_clearance,check_move)
    driver = 5
    tests = []
    for length,thickness,delta in [(76,13.5,0),(80,12.7,2)]:
        fixed = [72-delta,87-delta]
        floating = [123+delta,138+delta]
        beam = box(105-length/2,73-thickness/2,10,length,thickness,thickness)
        for x in fixed:
            beam = beam.cut(cylinder(x,73,9,5.05,16))
            # M5 x 12 with a 1 mm washer. Check cap plus approach from below.
            zero_overlap(base,cylinder(x,73,-8,8.5,13.7))
            zero_overlap(base,cylinder(x,73,5.7,10,1))
            zero_overlap(base,cylinder(x,73,5.7,5,12))
        for x in floating:
            beam = beam.cut(cylinder(x,73,9,4.05,16))
            zero_overlap(spider,cylinder(x,73,27.1,9,.8))
            zero_overlap(spider,cylinder(x,73,27.9,7,4))
            zero_overlap(spider,cylinder(x,73,15.9,4,12))
            zero_overlap(spider,cylinder(x,73,31.9,driver,35))
        zero_overlap(beam,base)
        zero_overlap(beam,spider)
        free_half = beam.intersect(box(94,60,9,52,26,17))
        tests.append(dict(length_mm=length,thickness_mm=thickness,
                          fixed_holes_x_mm=fixed, floating_holes_x_mm=floating,
                          shim_mm=round(13.5-thickness,1),
                          free_beam_to_base_vertical_clearance_mm=6.8))
        assert free_half.Volume()>1000 and free_half.distance(base)>=.99
        if length==76:
            reference_beam=beam

    assembly = cq.Assembly(name="P0_tabletop_scale")
    for name,shape,color in [
        ("P0_base",base,(.43,.55,.53)), ("Load_cell_reference",reference_beam,(.61,.62,.63)),
        ("Hidden_load_spider",spider,(.26,.42,.41)),("Floating_scale_deck",deck,(.82,.84,.80))]:
        assembly.add(shape,name=name,color=cq.Color(*color))
    assembly.export(str(HERE/"P0_scale.step"))
    result=dict(base_size_mm=[188,172,10],base_floor_mm=3.2,deck_top_mm=40,
                fixed_beam_seat_z_mm=10, counterbore_depth_mm=6.7,
                base_xy_bounds_mm=[11,-30,199,142],base_volume_cm3=round(base.Volume()/1000,2),
                moving_assembly_to_base_after_0p5_down_mm=round(check_move.distance(base),2),
                hx711_envelope_to_moving_assembly_after_0p5_down_mm=round(check_move.distance(amp_clearance),2),
                hx711_reserved_origin_mm=[147,102.5,3.2],hx711_reserved_size_mm=[40,25,13],
                fixed_M5_head_to_table_mm=.7, beam_variants=tests,
                checked="CAD geometry, screw passage, under-head washer and no parasitic contact. Thread fit, actual bore depth, accuracy and corner loading require the physical kit.",
                assembly_order="Install floating-end screws into the beam from above the spider before attaching the deck. Attach deck and spider with the four existing M3 x 12 screws and four M3 nuts while both are off the base. Install the base last through its two bottom counterbores.")
    (HERE/"base-check.json").write_text(json.dumps(result,indent=2),encoding="utf-8")
    print(json.dumps(result))


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--reference",type=Path,default=HERE.parent/"r12"/"Stowed.step")
    run(parser.parse_args().reference)
