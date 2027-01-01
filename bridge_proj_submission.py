# CIV102 design check (units: N, mm, MPa). Self-weight is ignored.

# change parameters here to iterate different designs
# height = total height; bays = spaces between diaphragms
MY_DESIGN = dict(top=120, layers=2, bot=70, height=100, tab=10, bays=4)

##


# Thickness of one matboard in mm
T = 1.27
# Position of each of the 6 wheels, measured from the leftmost wheel (mm)
AXLES = [0, 176, 340, 516, 680, 856]


# forces for ONE train position
# start = position of the leftmost wheel (0 = left support)
# gives back: biggest shear, where it is, biggest moment, where it is
# (positions are x in mm measured from the left support centre)

def forces_at(start, loads):
    wheels = [(start + x, P)
              for x, P in zip(AXLES, loads)
              if 0 <= start + x <= 1200]

    ''' takes moments about the right support to get upward force at left support'''
    left = sum(P * (1200 - a) / 1200 for a, P in wheels)

    V = left
    Vmax, xV = abs(V), 0            # shear just right of the left support
    Mmax, xM = 0, 0

    '''a = wheel position
    P = wheel's force '''
    for a, P in wheels:
        ''' moment at this wheel = (reaction x distance) minus the moment from every wheel to the left of it (b = position, Q = force)'''
        M = left * a - sum(Q * (a - b) for b, Q in wheels if b < a)
        if M > Mmax:
            Mmax, xM = M, a
        V = V - P                   # shear just right of this wheel
        if abs(V) > Vmax:
            Vmax, xV = abs(V), a
    return Vmax, xV, Mmax, xM


# largest shear and moment as the train moves (1 mm at a time)
# gives back: Vmax, Mmax, and where they happen:
# (train start, x) = leftmost wheel position, and x along the bridge

def max_forces(loads):
    Vmax, Mmax = 0, 0
    Vloc = Mloc = None
    for start in range(-AXLES[-1], 1201):
        v, xv, m, xm = forces_at(start, loads)
        if v > Vmax:
            Vmax, Vloc = v, (start, xv)
        if m > Mmax:
            Mmax, Mloc = m, (start, xm)
    return Vmax, Mmax, Vloc, Mloc


# train centred on the bridge (Deliverable 1 style)
# the middle of the train (between the first and last wheel) is at x = 600

def centred_forces(loads):
    start = (1200 - AXLES[-1]) / 2
    v, xv, m, xm = forces_at(start, loads)
    return v, m, (start, xv), (start, xm)


def show_forces(title, V, M, Vloc, Mloc):
    print(f"{title}")
    print(f"  Max shear  = {V:.1f} N at x = {Vloc[1]:g} mm "
          f"(leftmost wheel at {Vloc[0]:g} mm)")
    print(f"  Max moment = {M:.0f} Nmm at x = {Mloc[1]:g} mm "
          f"(leftmost wheel at {Mloc[0]:g} mm)")


# FOS for each failure mode
# inputs: top width, top layers, bottom width, web height (includes bottom flange), tab width, diaphragm number, shear, moment

# show=True also prints all the intermediate calculations

def check(top, layers, bot, web, tab, bays, V, M, show=False):
    tt = layers * T  # top flange thickness

    '''cut the cross-section into rectangles. y = 0 is the very bottom
    # order: bottom flange, both webs, both glue tabs, top flange
    '''
    parts = [(bot, 0, T), (2*T, T, web), (2*tab, web-T, web),
             (top, web, web+tt)]
    ''' cross-section area: width x height of each rectangle'''

    A = sum(b*(y2-y1) for b, y1, y2 in parts)

    ''' ybar of each section = sum(area x middle height) / total area'''

    ybar = sum(b*(y2-y1)*(y1+y2)/2 for b, y1, y2 in parts) / A

    ''' parallel axis theorem to calculate I

    b*h^3/12, plus area x distance^2 from centroid '''

    I = sum(b*(y2-y1)**3/12 + b*(y2-y1)*((y1+y2)/2-ybar)**2
            for b, y1, y2 in parts)

    def Q(cut):
        ''' first moment of area
        finds the area below the cut
        '''
        return sum(b*(min(y2, cut)-y1) * (ybar-(y1+min(y2, cut))/2)
                   for b, y1, y2 in parts if y1 < cut)

    '''compression stress at the very top: M*y/I'''
    comp = M * (web + tt - ybar) / I
    '''tension stress at the very bottom: M*y/I'''
    tens = M * ybar / I

    ''' matboard shear stress at the centroid: VQ/(Ib). b = two webs, so 2*T
    '''
    shear = V * Q(ybar) / (I * 2*T)
    ''' glue shear stress under the top flange: VQ/(Ib)
    b = two glued strips, each (tab width + web thickness) wide
    '''
    glue = V * Q(web) / (I * 2*(tab+T))

    '''buckling: k * (thickness / width)^2

    # pi^2 * E / (12*(1 - v^2))'''

    C = 3.14159265**2 * 4000 / (12 * (1 - 0.2**2))

    '''height of the middle of the top flange'''
    y_mid = web + tt/2
    '''Shear stress that buckles the web (k = 5)
    1200/bays is the spacing between diaphragms
    '''
    web_shear_cap = 5*C * ((T/(y_mid-T/2))**2 + (T/(1200/bays))**2)

    '''buckling capacities (MPa)
    widths: top middle = bot - T (between webs)
    top overhang = (top-bot)/2 + T/2 (outside the webs)
    web flexure = web - ybar (centroid up to the top flange)
    '''
    cap1 = 4*C * (tt/(bot-T))**2
    cap2 = 0.425*C * (tt/((top-bot)/2+T/2))**2
    cap3 = 6*C * (T/(web-ybar))**2

    if show:
        print("  --- intermediate calculations ---")
        print(f"  Area            = {A:.3f} mm^2")
        print(f"  ybar            = {ybar:.3f} mm (from the bottom)")
        print(f"  I               = {I:.2f} mm^4")
        print(f"  Q at centroid   = {Q(ybar):.2f} mm^3")
        print(f"  Q at glue line  = {Q(web):.2f} mm^3")
        print(f"  Top compression = {comp:.3f} MPa")
        print(f"  Bottom tension  = {tens:.3f} MPa")
        print(f"  Matboard shear  = {shear:.3f} MPa")
        print(f"  Glue shear      = {glue:.3f} MPa")
        print(f"  Top thickness   = {tt:.2f} mm")
        print(f"  Buckling 1 width {bot-T:.3f} mm -> capacity {cap1:.3f} MPa")
        print(f"  Buckling 2 width {(top-bot)/2+T/2:.3f} mm -> capacity {cap2:.3f} MPa")
        print(f"  Buckling 3 width {web-ybar:.3f} mm -> capacity {cap3:.3f} MPa")
        print(f"  Web shear buckling capacity = {web_shear_cap:.3f} MPa")
        print(f"  C (pi^2 E / 12(1-v^2)) = {C:.2f} MPa")
        print("  --- factors of safety ---")

    '''
    fos below 1 = failure
    strengths: 30 for tension, 6 for compression, 4 for shear, 2 for glue
    k values for buckling are 4 (on both sides), 0.425(one free side), 6 (web bending)

    web flexure width = web - ybar: from the centroid up to the top of the web
    '''

    ''' return all FOS values'''
    return {
        "tension": 30 / tens,
        "compression": 6 / comp,
        "matboard shear": 4 / shear,
        "glue shear": 2 / glue,
        "buckle top middle": cap1 / comp,
        "buckle top overhang": cap2 / comp,
        "buckle web flexure": cap3 / comp,
        "buckle web shear": web_shear_cap / shear,
    }


def show_fos(fos, weight):
    for name, value in fos.items():
        print(f"  FOS {name:22s}{value:7.2f}")
    worst = min(fos, key=fos.get)
    print(f"  Fails by {worst} at {fos[worst]*weight:.0f} N")


# Design 0 with the 400 N train (worst train position)
# 400 N shared equally between 6 wheels
# top 100, 1 layer, bottom 80, web 75, tab 5, 3 bays
V, M, Vloc, Mloc = max_forces([400/6] * 6)
print("DESIGN 0")
show_forces("Load Case 1 (400 N), worst train position", V, M, Vloc, Mloc)
show_fos(check(100, 1, 80, 75, 5, 3, V, M, show=True), 400)


# MY_DESIGN with the 400 N train (load case 1)
# 400 N shared equally between 6 wheels
d = MY_DESIGN
V, M, Vloc, Mloc = max_forces([400/6] * 6)
fos = check(d["top"], d["layers"], d["bot"], d["height"] - d["layers"]*T,
            d["tab"], d["bays"], V, M)
print()
print("MY DESIGN:", d)
show_forces("Load Case 1 (400 N), worst train position", V, M, Vloc, Mloc)
show_fos(fos, 400)


# MY_DESIGN with the 452 N train (locomotive at either end)
# locomotive wheels are 182/2 = 91 N
# Freight car wheels are 135/2 = 67.5 N (the locomotive is on the left)
loads = [91, 91, 67.5, 67.5, 67.5, 67.5]

r1 = max_forces(loads)
# reverse list to put locomotive on right
# (x positions are then measured from the same left support)
r2 = max_forces(loads[::-1])

V, xV = max((r1[0], r1[2]), (r2[0], r2[2]))
M, xM = max((r1[1], r1[3]), (r2[1], r2[3]))

# prints results for chosen design (load case 2)
fos = check(d["top"], d["layers"], d["bot"], d["height"] - d["layers"]*T,
            d["tab"], d["bays"], V, M)
print()
show_forces("Load Case 2 base (452 N), worst train position", V, M, xV, xM)
show_fos(fos, 452)