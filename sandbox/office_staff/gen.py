# Generates office_staff.forma (stylised office workers, Z-up, metres, facing -Y)
import math
L=[]
def ell(a,b,n=24,dy=0.0):
    return "["+", ".join(f"({a*math.cos(2*math.pi*i/n):.4f}, {b*math.sin(2*math.pi*i/n)+dy:.4f})" for i in range(n))+"]"
def loft(secs):  # secs: (z,a,b,dy)
    return "loft(["+", ".join(f"({z}, {ell(a,b,dy=dy)})" for z,a,b,dy in secs)+"])"
def M(name,c,rough=0.6,metal=0.0):
    return f'mat("{name}", color=({c[0]},{c[1]},{c[2]}), roughness={rough}, metallic={metal})'
def P(name, expr): L.append(f"{name} = {expr}")
def tube(pts,r): return "tube(["+", ".join(f"({x:.3f}, {y:.3f}, {z:.3f})" for x,y,z in pts)+f"], r={r})"
def mirror_pts(pts): return [(-x,y,z) for x,y,z in pts]

def head(p, X, zc, skin, hair, female):
    P(f"{p}_neck", f"cyl(0.045, 0.12, segs=24) | align_z0({zc-0.17:.3f}) | move({X},0.005,0) | smooth() | {M('skin',skin,0.55)}")
    P(f"{p}_head", f"sphere(0.1) | scale(0.88, 0.98, 1.18) | move({X}, 0, {zc}) | smooth() | {M('skin',skin,0.55)}")
    P(f"{p}_jaw", f"sphere(0.075) | scale(0.95, 0.95, 0.8) | move({X}, -0.015, {zc-0.06:.3f}) | smooth() | {M('skin',skin,0.55)}")
    P(f"{p}_ears", f"sphere(0.022, at=[({X-0.088:.3f}, 0.005, {zc}), ({X+0.088:.3f}, 0.005, {zc})]) | scale(1,1,1) | smooth() | {M('skin',skin,0.55)}")
    P(f"{p}_nose", f"sphere(0.016) | scale(0.8, 1.2, 1.4) | move({X}, -0.098, {zc-0.01:.3f}) | smooth() | {M('skin',skin,0.55)}")
    P(f"{p}_eyes_white", f"sphere(0.014, at=[({X-0.035:.3f}, -0.083, {zc+0.022:.3f}), ({X+0.035:.3f}, -0.083, {zc+0.022:.3f})]) | {M('eye_white',(0.97,0.97,0.97),0.3)}")
    P(f"{p}_pupils", f"sphere(0.008, at=[({X-0.035:.3f}, -0.095, {zc+0.022:.3f}), ({X+0.035:.3f}, -0.095, {zc+0.022:.3f})]) | {M('pupil',(0.12,0.08,0.05),0.2)}")
    P(f"{p}_brows", f"box(0.032, 0.008, 0.007, at=[({X-0.035:.3f}, -0.088, {zc+0.048:.3f}), ({X+0.035:.3f}, -0.088, {zc+0.048:.3f})]) | {M('brow',hair,0.7)}")
    lip = (0.75,0.30,0.32) if female else (0.70,0.42,0.38)
    P(f"{p}_mouth", f"sphere(0.012) | scale(2.0, 0.6, 0.55) | move({X}, -0.088, {zc-0.05:.3f}) | {M('lips',lip,0.4)}")
    if female:
        P(f"{p}_hair_cap", f"sphere(0.108) | scale(0.92, 1.0, 1.12) | cut(box(0.3, 0.2, 0.3) | move(0, -0.13, -0.06)) | move({X}, 0.012, {zc+0.012:.3f}) | smooth() | {M('hair',hair,0.5)}")
        P(f"{p}_hair_back", f"{loft([(zc-0.20,0.085,0.035,0.0),(zc-0.08,0.10,0.05,0.0),(zc+0.02,0.10,0.06,0.0)])} | move({X}, 0.065, 0) | smooth() | {M('hair',hair,0.5)}")
        P(f"{p}_bangs", f"sphere(0.05) | scale(1.3, 0.45, 0.55) | move({X+0.01:.3f}, -0.07, {zc+0.075:.3f}) | smooth() | {M('hair',hair,0.5)}")
        P(f"{p}_earrings", f"sphere(0.007, at=[({X-0.09:.3f}, 0.0, {zc-0.03:.3f}), ({X+0.09:.3f}, 0.0, {zc-0.03:.3f})]) | {M('gold',(0.95,0.78,0.35),0.25,0.9)}")
    else:
        P(f"{p}_hair_cap", f"sphere(0.104) | scale(0.92, 1.0, 1.05) | cut(box(0.3, 0.2, 0.3) | move(0, -0.12, -0.075)) | cut(box(0.3,0.3,0.2) | move(0,0.03,-0.155)) | move({X}, 0.008, {zc+0.03:.3f}) | smooth() | {M('hair',hair,0.5)}")
        P(f"{p}_hair_top", f"sphere(0.07) | scale(1.2, 1.1, 0.5) | move({X+0.015:.3f}, -0.03, {zc+0.105:.3f}) | smooth() | {M('hair',hair,0.5)}")
        # glasses
        P(f"{p}_glasses", f"torus(0.021, 0.0025) | rot(90,0,0) | move({X-0.036:.3f}, -0.099, {zc+0.022:.3f}) | add(torus(0.021, 0.0025) | rot(90,0,0) | move({X+0.036:.3f}, -0.099, {zc+0.022:.3f})) | add(box(0.03, 0.004, 0.004) | move({X}, -0.1, {zc+0.03:.3f})) | add(box(0.004, 0.09, 0.004, at=[({X-0.058:.3f}, -0.055, {zc+0.025:.3f}), ({X+0.058:.3f}, -0.055, {zc+0.025:.3f})])) | {M('frame_black',(0.05,0.05,0.05),0.3)}")
        P(f"{p}_lenses", f"cyl(0.019, 0.002, segs=24, axis=y, at=[({X-0.036:.3f}, -0.099, {zc+0.022:.3f}), ({X+0.036:.3f}, -0.099, {zc+0.022:.3f})]) | mat(\"lens_glass\", color=(0.8,0.9,1.0,0.25), alpha=0.25, transmission=0.8, double_sided=true)")

# ================= MAN =================
X=-0.35; p="man"
skin=(0.93,0.76,0.62); hair=(0.10,0.07,0.05)
shirt=(0.88,0.93,0.98); pants=(0.13,0.17,0.28); shoe=(0.08,0.05,0.04)
# shoes
P(f"{p}_shoes", f"sphere(0.05, at=[({X-0.10:.3f}, -0.04, 0.035), ({X+0.10:.3f}, -0.04, 0.035)]) | scale(1,1,1) | {M('shoe',shoe,0.25)}")
L[-1]=f"{p}_shoes = sphere(0.05) | scale(0.95, 2.2, 0.75) | cut(box(0.2,0.3,0.1) | move(0,0,-0.05)) | move({X-0.10:.3f}, -0.04, 0.0) | add(sphere(0.05) | scale(0.95, 2.2, 0.75) | cut(box(0.2,0.3,0.1) | move(0,0,-0.05)) | move({X+0.10:.3f}, -0.04, 0.0)) | smooth() | {M('shoe_leather',shoe,0.25)}"
P(f"{p}_soles", f"box(0.09, 0.22, 0.012, at=[({X-0.10:.3f}, -0.04, 0.006), ({X+0.10:.3f}, -0.04, 0.006)]) | {M('sole',(0.03,0.03,0.03),0.8)}")
for s,sx in (("l",-1),("r",1)):
    P(f"{p}_shin_{s}", f"cone(0.048, 0.06, 0.42) | align_z0(0.04) | move({X+sx*0.10:.3f}, 0, 0) | smooth() | {M('trousers',pants,0.7)}")
    P(f"{p}_thigh_{s}", f"cone(0.062, 0.085, 0.46) | align_z0(0.44) | move({X+sx*0.095:.3f}, 0, 0) | smooth() | {M('trousers',pants,0.7)}")
P(f"{p}_pelvis", f"{loft([(0.82,0.16,0.10,0),(0.90,0.175,0.11,0),(0.98,0.17,0.105,0)])} | move({X},0,0) | smooth() | {M('trousers',pants,0.7)}")
P(f"{p}_belt", f"{loft([(0.965,0.173,0.108,0),(1.005,0.172,0.107,0)])} | move({X},0,0) | smooth() | {M('belt',(0.06,0.04,0.03),0.4)}")
P(f"{p}_buckle", f"box(0.04, 0.008, 0.03) | move({X}, -0.112, 0.985) | {M('buckle',(0.85,0.85,0.88),0.2,0.95)}")
P(f"{p}_torso", f"{loft([(0.98,0.168,0.104,0),(1.12,0.165,0.10,0),(1.28,0.185,0.115,-0.005),(1.40,0.20,0.11,0),(1.45,0.17,0.09,0),(1.48,0.08,0.06,0)])} | move({X},0,0) | smooth() | {M('shirt',shirt,0.6)}")
P(f"{p}_collar", f"cone(0.065, 0.058, 0.04) | align_z0(1.45) | move({X}, 0.0, 0) | cut(box(0.05, 0.08, 0.06) | move({X}, -0.06, 1.47)) | smooth() | {M('shirt_collar',(0.95,0.97,1.0),0.5)}")
P(f"{p}_tie_knot", f"box(0.03, 0.02, 0.03) | rot(0,45,0) | move({X}, -0.09, 1.445) | {M('tie_red',(0.65,0.10,0.14),0.45)}")
P(f"{p}_tie", f"extrude2d([(-0.015, 0.0), (0.015, 0.0), (0.035, -0.36), (0.0, -0.40), (-0.035, -0.36)], 0, 0.008) | rot(90,0,0) | move({X}, -0.126, 1.43) | {M('tie_red',(0.65,0.10,0.14),0.45)}")
P(f"{p}_tie_stripes", f"box(0.045, 0.004, 0.005, at=[({X}, -0.135, 1.37 - i*0.07) for i in range(4)]) | {M('tie_stripe',(0.85,0.75,0.40),0.4)}")
P(f"{p}_pocket", f"box(0.07, 0.004, 0.07) | move({X+0.09:.3f}, -0.118, 1.29) | {M('shirt_pocket',(0.84,0.90,0.96),0.6)}")
P(f"{p}_pen", f"cyl(0.004, 0.06) | move({X+0.11:.3f}, -0.121, 1.315) | {M('pen_blue',(0.1,0.2,0.6),0.3)}")
P(f"{p}_buttons", f"cyl(0.005, 0.003, segs=12, axis=y, at=[({X+0.002:.3f}, -0.116, 1.05 + i*0.07) for i in range(3)]) | {M('button',(0.95,0.95,0.95),0.3)}")
for s,sx in (("l",-1),("r",1)):
    sh=(X+sx*0.20,0.0,1.43); el=(X+sx*0.24,0.01,1.15); wr=(X+sx*0.25,-0.03,0.90)
    P(f"{p}_shoulder_{s}", f"sphere(0.052) | move({sh[0]-sx*0.012:.3f},{sh[1]},{sh[2]-0.01:.3f}) | smooth() | {M('shirt',shirt,0.6)}")
    P(f"{p}_arm_{s}", f"{tube([sh,el,(wr[0],wr[1],wr[2]+0.05)],0.047)} | smooth() | {M('shirt',shirt,0.6)}")
    P(f"{p}_cuff_{s}", f"{tube([(wr[0],wr[1]+0.002,wr[2]+0.08),(wr[0],wr[1],wr[2]+0.045)],0.05)} | {M('shirt_collar',(0.95,0.97,1.0),0.5)}")
    P(f"{p}_wrist_{s}", f"{tube([(wr[0],wr[1],wr[2]+0.05),wr],0.032)} | {M('skin',skin,0.55)}")
    P(f"{p}_hand_{s}", f"sphere(0.045) | scale(0.6, 0.95, 1.25) | move({wr[0]:.3f}, {wr[1]-0.005:.3f}, {wr[2]-0.05:.3f}) | smooth() | {M('skin',skin,0.55)}")
P(f"{p}_watch", f"torus(0.033, 0.008) | move({X-0.25:.3f}, -0.03, 0.935) | {M('watch_steel',(0.75,0.76,0.78),0.2,0.9)}")
# lanyard + badge
P(f"{p}_lanyard", f"{tube([(X-0.05,-0.06,1.46),(X-0.07,-0.11,1.35),(X-0.03,-0.14,1.22)],0.005)} | add({tube([(X+0.05,-0.06,1.46),(X+0.03,-0.115,1.30),(X-0.03,-0.14,1.22)],0.005)}) | {M('lanyard_blue',(0.10,0.35,0.75),0.6)}")
P(f"{p}_badge", f"box(0.055, 0.005, 0.08) | move({X-0.03:.3f}, -0.142, 1.175) | {M('badge_white',(0.97,0.97,0.97),0.3)}")
P(f"{p}_badge_photo", f"box(0.022, 0.003, 0.027) | move({X-0.03:.3f}, -0.146, 1.19) | {M('badge_photo',(0.45,0.60,0.80),0.4)}")
P(f"{p}_badge_band", f"box(0.055, 0.003, 0.012) | move({X-0.03:.3f}, -0.146, 1.145) | {M('lanyard_blue',(0.10,0.35,0.75),0.6)}")
head(p, X, 1.635, skin, hair, False)

# ================= WOMAN =================
X=0.35; p="woman"
skin=(0.96,0.80,0.68); hair=(0.20,0.11,0.06)
blouse=(0.96,0.80,0.84); skirt=(0.20,0.20,0.24); heel=(0.08,0.06,0.07)
for s,sx in (("l",-1),("r",1)):
    x=X+sx*0.065
    P(f"{p}_heel_{s}", f"sphere(0.04) | scale(0.9, 2.1, 0.7) | cut(box(0.2,0.3,0.1) | move(0,0,-0.05)) | rot(-12,0,0) | move({x:.3f}, -0.045, 0.045) | smooth() | {M('heel_shoe',heel,0.2)}")
    P(f"{p}_heel_spike_{s}", f"cone(0.012, 0.007, 0.065) | align_z0(0.0) | move({x:.3f}, 0.035, 0) | {M('heel_shoe',heel,0.2)}")
    P(f"{p}_calf_{s}", f"cone(0.033, 0.05, 0.40) | align_z0(0.06) | move({x:.3f}, 0, 0) | smooth() | {M('skin',skin,0.55)}")
    P(f"{p}_knee_{s}", f"sphere(0.05) | scale(1,1,1.3) | move({x:.3f}, -0.003, 0.47) | smooth() | {M('skin',skin,0.55)}")
P(f"{p}_skirt", f"{loft([(0.44,0.15,0.10,0),(0.70,0.175,0.115,0),(0.86,0.175,0.115,0),(0.95,0.135,0.095,0)])} | move({X},0,0) | smooth() | {M('skirt',skirt,0.7)}")
P(f"{p}_skirt_slit", f"box(0.004, 0.004, 0.10) | move({X}, 0.102, 0.49) | {M('skirt_seam',(0.1,0.1,0.12),0.7)}")
P(f"{p}_waistband", f"{loft([(0.94,0.137,0.097,0),(0.975,0.132,0.094,0)])} | move({X},0,0) | smooth() | {M('waist_belt',(0.10,0.08,0.08),0.4)}")
P(f"{p}_torso", f"{loft([(0.95,0.13,0.092,0),(1.04,0.122,0.088,0),(1.16,0.15,0.11,-0.012),(1.24,0.155,0.105,-0.008),(1.32,0.165,0.092,0),(1.37,0.13,0.08,0),(1.39,0.065,0.05,0)])} | move({X},0,0) | smooth() | {M('blouse',blouse,0.55)}")
P(f"{p}_collar", f"extrude2d([(-0.05,0.0),(0.0,-0.06),(0.05,0.0),(0.035,0.012),(0.0,-0.035),(-0.035,0.012)], 0, 0.006) | rot(90,0,0) | move({X}, -0.07, 1.395) | {M('blouse_collar',(0.99,0.95,0.96),0.5)}")
P(f"{p}_necklace", f"torus(0.055, 0.003) | rot(20,0,0) | move({X}, -0.02, 1.36) | {M('gold',(0.95,0.78,0.35),0.25,0.9)}")
P(f"{p}_pendant", f"sphere(0.009) | move({X}, -0.082, 1.335) | {M('pearl',(0.98,0.97,0.94),0.2,0.2)}")
P(f"{p}_buttons", f"cyl(0.0045, 0.003, segs=12, axis=y, at=[({X:.3f}, -0.104, 1.02 + i*0.065) for i in range(3)]) | {M('pearl',(0.98,0.97,0.94),0.2,0.2)}")
# arms: left hangs, right bent holding a folder
sh=(X-0.165,0.0,1.345); el=(X-0.20,0.01,1.10); wr=(X-0.215,-0.02,0.88)
P(f"{p}_shoulder_l", f"sphere(0.048) | move({sh[0]:.3f},0,{sh[2]-0.01:.3f}) | smooth() | {M('blouse',blouse,0.55)}")
P(f"{p}_arm_l", f"{tube([sh,(sh[0]-0.01,0.005,1.22)],0.042)} | smooth() | {M('blouse',blouse,0.55)}")
P(f"{p}_forearm_l", f"{tube([(sh[0]-0.012,0.005,1.23),el,(wr[0],wr[1],wr[2]+0.03)],0.032)} | smooth() | {M('skin',skin,0.55)}")
P(f"{p}_hand_l", f"sphere(0.038) | scale(0.6, 0.95, 1.25) | move({wr[0]:.3f}, {wr[1]:.3f}, {wr[2]-0.03:.3f}) | smooth() | {M('skin',skin,0.55)}")
P(f"{p}_bracelet", f"torus(0.033, 0.005) | move({wr[0]:.3f}, {wr[1]:.3f}, {wr[2]+0.04:.3f}) | {M('gold',(0.95,0.78,0.35),0.25,0.9)}")
sh=(X+0.165,0.0,1.345); el=(X+0.20,0.02,1.10); wr=(X+0.10,-0.17,1.08)
P(f"{p}_shoulder_r", f"sphere(0.048) | move({sh[0]:.3f},0,{sh[2]-0.01:.3f}) | smooth() | {M('blouse',blouse,0.55)}")
P(f"{p}_arm_r", f"{tube([sh,(sh[0]+0.01,0.008,1.22)],0.042)} | smooth() | {M('blouse',blouse,0.55)}")
P(f"{p}_forearm_r", f"{tube([(sh[0]+0.012,0.008,1.23),el,wr],0.032)} | smooth() | {M('skin',skin,0.55)}")
P(f"{p}_hand_r", f"sphere(0.038) | scale(0.9, 1.1, 0.7) | move({wr[0]-0.02:.3f}, {wr[1]-0.02:.3f}, {wr[2]:.3f}) | smooth() | {M('skin',skin,0.55)}")
P(f"{p}_folder", f"box(0.23, 0.31, 0.018) | rot(-62,0,15) | move({X+0.04:.3f}, -0.155, 1.15) | bevel(vertical, 0.005) | {M('folder_blue',(0.15,0.40,0.75),0.4)}")
P(f"{p}_folder_paper", f"box(0.21, 0.29, 0.008) | rot(-62,0,15) | move({X+0.035:.3f}, -0.168, 1.152) | {M('paper',(0.98,0.98,0.96),0.7)}")
P(f"{p}_badge_clip", f"box(0.012, 0.006, 0.02) | move({X+0.08:.3f}, -0.108, 1.29) | {M('watch_steel',(0.75,0.76,0.78),0.2,0.9)}")
P(f"{p}_badge", f"box(0.05, 0.005, 0.07) | move({X+0.08:.3f}, -0.112, 1.245) | {M('badge_white',(0.97,0.97,0.97),0.3)}")
P(f"{p}_badge_band", f"box(0.05, 0.003, 0.012) | move({X+0.08:.3f}, -0.116, 1.22) | {M('lanyard_red',(0.80,0.15,0.20),0.6)}")
head(p, X, 1.53, skin, hair, True)

open("/home/user/forma/sandbox/office_staff/office_staff.forma","w").write("# Office staff: 1 man + 1 woman (stylised) — Z-up, metres, facing -Y\n"+"\n".join(L)+"\n")
