from pymol import cmd
from math import cos, sin, radians, sqrt

def crystal_axes():

    # Get symmetry information
    a,b,c,alpha,beta,gamma,sg = cmd.get_symmetry()

    alpha = radians(alpha)
    beta  = radians(beta)
    gamma = radians(gamma)

    # Crystallographic basis vectors
    avec = [a,0,0]

    bvec = [
        b*cos(gamma),
        b*sin(gamma),
        0
    ]

    cx = c*cos(beta)

    cy = c*(cos(alpha)-cos(beta)*cos(gamma))/sin(gamma)

    cz = sqrt(c*c - cx*cx - cy*cy)

    cvec = [cx,cy,cz]

    # Clean up old objects if they exist
    cmd.delete("a_axis")
    cmd.delete("b_axis")
    cmd.delete("c_axis")
    cmd.delete("origin_o")

    cmd.delete("a_line")
    cmd.delete("b_line")
    cmd.delete("c_line")

    # Create origin_o
    cmd.pseudoatom("origin_o", pos=[0,0,0])

    # Create axis endpoints
    cmd.pseudoatom("a_axis", pos=avec, label='"a"')
    cmd.pseudoatom("b_axis", pos=bvec, label='"b"')
    cmd.pseudoatom("c_axis", pos=cvec, label='"c"')

    # Show spheres
    cmd.show("spheres", "a_axis b_axis c_axis origin_o")
    cmd.set("sphere_scale", 1.5)

    # Draw lines
    cmd.distance("a_line", "origin_o", "a_axis")
    cmd.distance("b_line", "origin_o", "b_axis")
    cmd.distance("c_line", "origin_o", "c_axis")

    # Optional colors
    cmd.color("red", "a_axis a_line")
    cmd.color("blue", "b_axis b_line")
    cmd.color("green", "c_axis c_line")
    cmd.color("yellow", "origin_o")

# Register as PyMOL command
cmd.extend("crystal_axes", crystal_axes)