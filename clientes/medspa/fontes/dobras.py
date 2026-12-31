# lençol com sobra, bordas presas: python dobras.py lx ly res sobra dobra ang amp semente saida
import sys, os; sys.path.insert(0, '.')
from base import *
lx, ly, r, SOB, DOB, ANG, AMP, SEM = [float(q) for q in sys.argv[1:9]]; out = sys.argv[9]; GR, FR, SM = float(sys.argv[10]), int(sys.argv[11]), int(sys.argv[12])
s = limpa(); s.gravity = (0, 0, -GR); ca, sa = math.cos(ANG), math.sin(ANG)
ch = pano(40, 40, 2, 0, nome='chao'); ch.modifiers.new('c', 'COLLISION'); ch.collision.thickness_outer = .012; ch.collision.cloth_friction = 3
def onda(x, y):
    u = x*ca+y*sa; v = -x*sa+y*ca; w = u+.9*noise.noise(Vector((x*.28, y*.28, SEM)))+.25*noise.noise(Vector((x*.8, y*.8, SEM+3)))
    a = .35+1.1*max(0, noise.noise(Vector((x*.22, y*.22, SEM+9)))+.35)
    return AMP*a*(1+math.sin(w*3.6))*.5+.05*noise.noise(Vector((u*2.2, v*.5, SEM+5)))
p = pano(lx, ly, r, .06, onda)
g = p.vertex_groups.new(name='borda')
for v in p.data.vertices:
    if abs(v.co.x) > lx/2-r*.6 or abs(v.co.y) > ly/2-r*.6: g.add([v.index], 1, 'REPLACE'); v.co.z = .02
c = p.modifiers.new('c', 'CLOTH'); q = c.settings; q.quality = 6; q.mass = .2; q.tension_stiffness = q.compression_stiffness = 15; q.shear_stiffness = 3; q.bending_stiffness = DOB; q.tension_damping = q.compression_damping = 5; q.bending_damping = .5; q.air_damping = 1.5
q.vertex_group_mass = 'borda'; q.shrink_min = -SOB
c.collision_settings.collision_quality = 3; c.collision_settings.distance_min = .012; c.collision_settings.use_self_collision = True; c.collision_settings.self_distance_min = .02
c.point_cache.frame_end = 60; s.frame_end = 60; roda(FR); p = congela(p); p.name = 'pano'; p.modifiers.new('s', 'SMOOTH').iterations = SM; p.modifiers.new('u', 'SUBSURF').render_levels = 1
p.data.materials.append(seda()); ch.data.materials.append(mat('cafe', hx(CAFE)))
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(out+'.blend'))
mundo(s, hx('#4a3730'), .35)
area('raso', (-8, 3.5, 3.0), (0, 0, 0), 1.2, 900, hx('#FFF1DE'), 7); area('contra', (3.5, 7.5, 3.4), (0, 0, 0), 9, 420, hx('#F0D0A0'), .8); area('cheia', (5, -6, 6), (0, 0, 0), 5, 150, hx('#F3D6CC'))
camera((0, -2, 11), (0, -.1, 0), 40); tira(os.path.abspath(out+'.png'), 800, 450, 24)
